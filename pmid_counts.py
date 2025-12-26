import pandas as pd

# CSV読み込み
df = pd.read_csv("output_20251222.csv")

# PMIDs をリスト化
df["PMID"] = df["PMIDs"].str.split(";")

# 1 PMID = 1 行 に展開
df_exploded = df.explode("PMID").reset_index(drop = True)

# PMIDごとに集計
result = (
    df_exploded
    .groupby("PMID")
    .agg(
        metaboloimics=("Metabolite", lambda x: "、".join(sorted(set(x)))),
        counts=("Metabolite", "nunique")
    )
    .reset_index()
)

result = result.sort_values("counts",ascending = False)

# 保存
result.to_csv("pmid_summary.csv", index=False, encoding="utf-8")
