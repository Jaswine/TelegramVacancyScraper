import re

def extract_peer_id(peer_id) -> str:
    """
        Достаём id источника сообщения
    """
    raw_peer_id = getattr(peer_id, "channel_id", None) or getattr(
        peer_id, "chat_id", None
    ) or getattr(peer_id, "user_id", None) or str(peer_id)
    return str(raw_peer_id)

def extract_apply_url(reply_markup) -> str | None:
    """
        Достаем ссылку, если под сообщением имеется кнопка для отклика
    """
    if not reply_markup:
        return None

    urls: list[tuple[str, str]] = []  # (текст кнопки, url)
    for row in getattr(reply_markup, "rows", None) or []:
        for button in getattr(row, "buttons", None) or []:
            # новая схема: button.type.url; старая: button.url
            url = getattr(getattr(button, "type", None), "url", None) or getattr(button, "url", None)
            if url:
                urls.append((getattr(button, "text", "") or "", url))

    if not urls:
        return None

    return urls[0][1]

def build_post_url(channel: str, message_id: int, peer_id: str | None = None) -> str:
    """
        Формирование ссылки на пост. channel: username канала или None для приватного.
    """
    if channel and not channel.lstrip("-").isdigit():
        return f"https://t.me/{channel}/{message_id}"
    # приватный канал: нужен числовой id без -100
    cid = str(peer_id or channel).removeprefix("-100")
    return f"https://t.me/c/{cid}/{message_id}"


def matches_keywords(text: str, keywords: list[str] | None) -> bool:
    """
        Фильтруем сообщение на наличие ключевых слов
    """
    if not keywords:
        return True
    text_lower = text.lower()
    return any(kw in text_lower for kw in keywords)

def matches_negative_keywords(text: str, negative_keywords: list[str] | None) -> bool:
    """
        Фильтруем сообщение на наличие ненужных ключевых слов
    """
    if not negative_keywords:
        return True
    text_lower = text.lower()
    return any(kw not in text_lower for kw in negative_keywords)



_F = re.IGNORECASE | re.MULTILINE


def _rx(pattern: str) -> re.Pattern:
    return re.compile(pattern, _F)


# (название категории, regex, вес). Категория считается один раз, сколько бы раз она ни встретилась
SIGNALS: list[tuple[str, re.Pattern, int]] = [
    ("hashtag", _rx(r"#(вакансия|vacancy|job|jobs|hiring|itjob|работа|ваканcии)\b"), 2),
    ("hiring_phrase", _rx(
        r"\b(требуется|требуются|мы ищем|ищем|в команду|открыта вакансия|"
        r"we are hiring|we're hiring|now hiring|looking for|join (our|us|the)|open position)\b"
    ), 2),
    ("duties", _rx(
        r"\b(обязанности|задачи|что нужно делать|что делать|чем предстоит заниматься|"
        r"responsibilit\w+|duties|what you.ll do|key tasks)\b"
    ), 2),
    ("requirements", _rx(
        r"\b(требовани\w+|кого (мы )?ищем|кто нужен|будет плюсом|"
        r"requirements?|qualifications?|must[- ]have|nice[- ]to[- ]have|your profile)\b"
    ), 2),
    ("offer", _rx(
        r"\b(условия|мы предлагаем|что предлагаем|что компания предлагает|мы обеспечиваем|"
        r"benefits|we offer|what we offer|perks|compensation)\b"
    ), 2),
    ("apply", _rx(
        r"\b(откликнуть\w*|отклик\w*|присылайте (резюме|cv)|пишите в (лс|личные)|"
        r"контакты|apply( now| here)?|send (your )?(cv|resume)|to apply)\b"
    ), 2),
    ("salary", _rx(
        r"[$€£₽]\s?\d|\d[\d\s.,]*\s?(usd|usdt|eur|rub|₽|\$|€|k\b|к\b|тыс)|"
        r"\b(зарплат\w*|зп|оклад|вилка|доход|оплата|salary|per year|/year|в год)\b"
    ), 1),
    ("work_format", _rx(
        r"\b(remote|hybrid|on-?site|full[- ]?time|part[- ]?time|удал[её]н\w*|гибрид\w*|"
        r"офис|оффлайн|график\s*\d/\d|полная занятость|частичная занятость|фриланс)\b"
    ), 1),
    ("experience", _rx(
        r"\b\d+\+?\s*(лет|года|год|years?|yrs)\b|\b(опыт\w*|experience)\b|без опыта"
    ), 1),
    ("job_title", _rx(
        r"\b(developer|engineer|manager|designer|analyst|devops|qa|lead|recruiter|marketer|"
        r"разработчик\w*|инженер\w*|менеджер\w*|дизайнер\w*|аналитик\w*|оператор\w*|"
        r"тестировщик\w*|специалист\w*|руководитель)\b"
    ), 1),
]

# Структурные поля «Ключ: значение» — достаточно двух штук
_FIELD_LINE = _rx(
    r"^\W*(должность|позиция|position|role|компания|company|город|location|"
    r"занятость|формат работы|график|оплата|зарплата|salary)\s*[:：]"
)

# Штрафы: резюме соискателей, вебинары, статистика, реклама
NOISE: list[tuple[str, re.Pattern, int]] = [
    ("resume", _rx(r"#резюме|#resume|\bищу работу\b|\bopen to work\b|\blooking for (a )?(job|new role)\b"), -5),
    ("event", _rx(r"\b(вебинар\w*|webinar|эфир\w*|митап|meetup|конференци\w+)\b"), -4),
    ("stats", _rx(r"\b(в цифрах|итоги недели|дайджест|digest)\b"), -4),
    ("promo", _rx(r"\b(розыгрыш|промокод|скидк\w+|giveaway|promo code)\b"), -4),
]


def vacancy_score(text: str) -> int:
    score = sum(w for _, rx, w in SIGNALS if rx.search(text))
    if len(_FIELD_LINE.findall(text)) >= 2:
        score += 3
    score += sum(w for _, rx, w in NOISE if rx.search(text))
    return score


def looks_like_vacancy(text: str, threshold: int = 2) -> bool:
    """
        Фильтруем сообщение на наличие ключевых слов
    """
    return bool(text) and vacancy_score(text) >= threshold