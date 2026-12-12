import { useState, useEffect, useRef } from 'react'
import { exportSettings, importSettings } from "./utils/settingsFile";
import styles from './App.module.css'
import { $axios } from './api'

function App() {
  const [vacancies, setVacancies] = useState([])
  const [vacanciesData, setVacanciesData] = useState("")

  const [channels, setChannels] = useState([])
  const [keywords, setKeywords] = useState([])
  const [negative_keywords, setNegativeKeywords] = useState([])

  // Поля ввода (черновики) сохранять не нужно
  const [channelNickname, setChannelNickname] = useState("")
  const [keywordName, setKeywordName] = useState("")
  const [negativeKeywordName, setNegativeKeywordName] = useState("")

  const [period, setPeriod] = useState(0)

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("")


  useEffect(() => {
		// getVacancies()
	}, [])

  const getVacancies = () => {
    setLoading(true)
    setVacancies([])

		$axios.post('/parse', {
      channels: channels,
      keywords: keywords,
      negative_keywords: negative_keywords,
      period: period,
		})
			.then((response) => {
				console.log(response.data)
        setVacanciesData(response.data)
				setVacancies(response.data.items)
        setError("")
			})
			.catch((error) => {
				console.log(error)
        setError(error)
			})
      .finally(() => {
        setLoading(false)
      })
	}


  const formatDate = (iso: string) =>
    new Date(iso).toLocaleString("ru-RU", {
      day: "numeric",
      month: "long",
      hour: "2-digit",
      minute: "2-digit",
    });

  const fileInput = useRef<HTMLInputElement>(null);

  const handleImport = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    try {
      const s = await importSettings(file);
      if (s.channels) setChannels(s.channels);
      if (s.keywords) setKeywords(s.keywords);
      if (s.negative_keywords) setNegativeKeywords(s.negative_keywords);
      if (s.period !== undefined) setPeriod(s.period);
    } catch {
      alert("Не удалось прочитать файл: проверь формат");
    }
    e.target.value = ""; // чтобы можно было выбрать тот же файл повторно
  };


  return (
    <div className={styles.vacancy}>

      <div className={styles.vacancy__top}>
        <h2>✨ Jobs  ∙  {vacanciesData.total}</h2>
      </div>

      <div className={styles.vacancy__inner}>
        <div className={styles.vacancy__left}>

          

          {/* Error message */}
          {error && (
            <div className={styles.vacancy__error}>
              <p>⚠️ {error.message}</p>
            </div>
          )}

          {loading ? (
            <div className={styles.loader} />
          ) :(
            <div className={styles.vacancy__list}>
              {vacancies ? vacancies.map(vacancy => 
                <div className={styles.vacancy__item} key={vacancy.id}>
                  <p>{vacancy.message}</p>
                  <div className={styles.vacancy__item__channel}>
                    <span>👀 {vacancy.views}</span>
                    <div>
                      <span>{formatDate(vacancy.date)}</span>
                    </div>
                  </div>
                  <div className={styles.vacancy__item__channel}>
                    {vacancy.post_url && 
                      <a className={styles.button} href={vacancy.post_url} target="_blank" rel="noopener noreferrer">Open ↗️</a>}
                    {vacancy.reply_button_url && 
                      <a className={styles.button} href={vacancy.reply_button_url} target="_blank" rel="noopener noreferrer">Apply 📨</a>}
                  </div>
                </div>
            ) : <p>No vacancies found</p>}

            </div>
          )}
        </div>

        <div className={styles.vacancy__right}>
          <div className={styles.vacancy__filters}>

            <div className={styles.vacancy_filters_buttons}>
              <button onClick={() => exportSettings({ channels, keywords, negative_keywords, period })}>
                Export ⬇
              </button>
                <button onClick={() => fileInput.current?.click()}>Import ⬆</button>
                <input
                  ref={fileInput}
                  type="file"
                  accept=".json,.txt"
                  onChange={handleImport}
                  hidden
                />
            </div>
            
            {/* Channel filters */}
            <div className={styles.vacancy__filters__item}>
              <label>Channel:</label>
                <div className={styles.vacancy__filters__item__form}>
                  <input
                  type="text" 
                  value={channelNickname}
                  onChange={(e) => setChannelNickname(e.target.value)}
                  onKeyDown={(e) => {
                    if (e.key === 'Enter') {
                      setChannels([...channels, channelNickname])
                      setChannelNickname("")
                    }
                  }}
                  placeholder="Enter channel..."
                  required />
                  <button onClick={() => {
                    setChannels([...channels, channelNickname])
                    setChannelNickname("")
                  }}>+</button>
                </div>

                <div className={styles.vacancy__filters__item__list}>
                  {channels ? channels.map(channel => 
                    <span className={styles.vacancy__filters__item__list__item} key={channel}>
                      {channel}
                      <button onClick={() => setChannels(channels.filter((c) => c !== channel))}>x</button>
                    </span>
                  ) : <></>}
                </div>
            </div>

            {/* Keyword filters */}
            <div className={styles.vacancy__filters__item}>
              <label>Keywords:</label>
                <div className={styles.vacancy__filters__item__form}>
                  <input
                    type="text" 
                    value={keywordName}
                    onChange={(e) => setKeywordName(e.target.value)}
                    onKeyDown={(e) => {
                      if (e.key === 'Enter') {
                        setKeywords([...keywords, keywordName])
                        setKeywordName("")
                      }
                    }}
                    placeholder="Enter keyword..."
                    required />
                    <button onClick={() => {
                      setKeywords([...keywords, keywordName])
                      setKeywordName("")
                    }}>+</button>
                </div>
                <div className={styles.vacancy__filters__item__list}>
                  {keywords ? keywords.map(keyword => 
                    <div className={styles.vacancy__filters__item__list__item} key={keyword}>
                      {keyword}
                      <button onClick={() => setKeywords(keywords.filter((k) => k !== keyword))}>x</button>
                    </div>
                  ) : <></>}
                </div>
            </div>

            {/* Negative keyword filters */}
            <div className={styles.vacancy__filters__item}>
              <label>Negative Keywords:</label>
                <div className={styles.vacancy__filters__item__form}>
                  <input
                    type="text" 
                    value={negativeKeywordName}
                    onChange={(e) => setNegativeKeywordName(e.target.value)}
                    onKeyDown={(e) => {
                      if (e.key === 'Enter') {
                        setNegativeKeywords([...negative_keywords, negativeKeywordName])
                        setNegativeKeywordName("")
                      }
                    }}
                    placeholder="Enter negative keyword..."
                    required />
                    <button onClick={() => {
                      setNegativeKeywords([...negative_keywords, negativeKeywordName])
                      setNegativeKeywordName("")
                    }}>+</button>
                </div>

                  <div className={styles.vacancy__filters__item__list}>
                    {negative_keywords ? negative_keywords.map(negativeKeyword => 
                      <div className={styles.vacancy__filters__item__list__item} key={negativeKeyword}>
                        {negativeKeyword}
                        <button onClick={() => setNegativeKeywords(negative_keywords.filter((k) => k !== negativeKeyword))}>x</button>
                      </div>
                    ) : <></>}
                  </div>
            </div>

            {/* Period filter */}
            <div className={styles.vacancy__filters__item}>
              <label>Period (days):</label>
                <input
                  type="integer" 
                  value={period}
                  onChange={(e) => setPeriod(parseInt(e.target.value) || 0)}
                  placeholder="Enter days count..."
                  required />
            </div>

            <button className={styles.search__button} onClick={getVacancies}>Search 🔎</button>

          </div>
        </div>
      </div>
      
    </div>
  )
}

export default App
