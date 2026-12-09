export type Settings = {
  channels: string[];
  keywords: string[];
  negative_keywords: string[];
  period: number;
};

export function exportSettings(settings: Settings) {
  const blob = new Blob([JSON.stringify(settings, null, 2)], {
    type: "application/json",
  });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "vacancy-settings.json";
  a.click();
  URL.revokeObjectURL(url);
}

const cleanChannel = (s: string) =>
  s.trim().replace(/^https?:\/\/t\.me\//, "").replace(/^@/, "");

const uniqueStrings = (v: unknown, clean = (s: string) => s.trim()): string[] =>
  Array.isArray(v)
    ? [...new Set(v.filter((x) => typeof x === "string").map(clean).filter(Boolean))]
    : [];

export async function importSettings(file: File): Promise<Partial<Settings>> {
  const text = await file.text();

  // .txt: один канал на строку
  if (file.name.endsWith(".txt")) {
    const lines = text
      .split(/\r?\n/)
      .map((l) => l.split("#")[0])
      .filter((l) => l.trim());
    return { channels: uniqueStrings(lines, cleanChannel) };
  }

  const data = JSON.parse(text); // бросит ошибку на битом файле
  const result: Partial<Settings> = {};
  if ("channels" in data) result.channels = uniqueStrings(data.channels, cleanChannel);
  if ("keywords" in data) result.keywords = uniqueStrings(data.keywords);
  if ("negative_keywords" in data) result.negative_keywords = uniqueStrings(data.negative_keywords);
  if (typeof data.period === "number") result.period = data.period;
  return result;
}