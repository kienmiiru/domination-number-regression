from sr import run, random_subset, clean_constants, print_result
import pandas as pd

df = pd.read_csv('dataset/10. C_n(m).csv')
X = df[["n"]].to_numpy()
y = df["gamma"].to_numpy()

X, y = random_subset(X, y, 50)

original = run(X, y, 'C_n(m)')
cleaned = clean_constants(original)

print_result(original, cleaned)