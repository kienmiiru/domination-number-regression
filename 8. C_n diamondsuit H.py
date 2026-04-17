from sr import run, random_subset, clean_constants, print_result
import pandas as pd

df = pd.read_csv('dataset/8. C_n diamondsuit H.csv')
X = df[["n"]].to_numpy()
y = df["gamma"].to_numpy()

X, y = random_subset(X, y, 4)

original = run(X, y, 'C_n diamondsuit H')
cleaned = clean_constants(original)

print_result(original, cleaned)