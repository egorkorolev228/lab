import pandas as pd

players = {
    "name": ["Arthas", "Jaina", "Thrall", "Sylvanas", "Illidan", "Anduin"],
    "level": [60, 45, 52, 78, 71, 33],
    "klass": ["Воин", "Маг", "Шаман", "Лучник", "Демонолог", "Паладин"],
    "donate": [500, 1200, 300, 2400, 1800, 150]
}
df = pd.DataFrame(players)
print("Задание 1 — head(2):")
print(df.head(2))

df.to_csv("dataset.csv", index=False, encoding="utf-8")
df2 = pd.read_csv("dataset.csv", encoding="utf-8")
print("\nЗадание 2 — info():")
df2.info()

result = df[(df["level"] > 50) & (df["klass"] == "Маг")]
print("\nЗадание 3 — фильтр (level>50 и Маг):")
print(result)

top = df.sort_values("donate", ascending=False)
print("\nЗадание 4 — топ-3 по донатам:")
print(top.head(3))

df["tax"] = df["donate"] * 0.13
print("\nЗадание 5 — колонка tax:")
print(df[["name", "donate", "tax"]].head(3))


avg = df.groupby("klass")["donate"].mean()
print("\nЗадание 6 — средний донат по классу:")
print(avg)


rich = df[df["level"] > 50]
rich.to_csv("rich_players.csv", index=False, encoding="utf-8")
print("\nЗадание 7 — сохранено строк:", len(rich))