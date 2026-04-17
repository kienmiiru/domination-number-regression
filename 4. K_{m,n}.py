from sr import run, random_subset, clean_constants, print_result
import pandas as pd

df = pd.read_csv('dataset/4. K_{m,n}.csv')
X = df[["n"]].to_numpy()
y = df["gamma"].to_numpy()

X, y = random_subset(X, y, 1)

original = run(X, y, 'K_{m,n}')
cleaned = clean_constants(original)

print_result(original, cleaned)