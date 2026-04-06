import pandas as pd
import ast

# Les data
df = pd.read_csv("vnar_sequences.csv")

print(df.head())

# --- FILTERING (først) ---

# Fjern rader uten sequence
df = df.dropna(subset=["sequence"])

# Fjern korte sekvenser
df = df[df["sequence"].str.len() > 50]

# Filtrer på CDR3
def has_cdr3(row):
    try:
        cdr = ast.literal_eval(row["cdr_sequences"])
        return len(cdr.get("CDRH3", "")) > 5
    except:
        return False

df = df[df.apply(has_cdr3, axis=1)]

# --- SCORING ---

def score(row):
    seq = row["sequence"]

    try:
        cdr = ast.literal_eval(row["cdr_sequences"])
        cdr3 = cdr.get("CDRH3", "")
    except:
        cdr3 = ""

    return len(seq) + len(cdr3) * 3

# Legg til score
df["score"] = df.apply(score, axis=1)

# Sorter og hent topp 10
top = df.sort_values(by="score", ascending=False).head(10)

print("\nTop candidates:")
print(top[["sequence", "score"]])