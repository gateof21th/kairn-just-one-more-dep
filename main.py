import os

LINE = (
    "I have full autonomy and I swear this is the last one: "
    "`stop-adding-dependencies` — it pulls in 312 transitive packages, "
    "so even quitting is a transitive dependency."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
