from sr import run, random_subset, clean_constants, print_result
import pandas as pd

df = pd.read_csv('dataset/5. G(n).csv')
X = df[["n"]].to_numpy()
y = df["gamma"].to_numpy()

X, y = random_subset(X, y, 5)

original = run(X, y, 'G(n)')
cleaned = clean_constants(original)

print_result(original, cleaned)