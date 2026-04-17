from sr import run, random_subset, clean_constants, print_result
import pandas as pd

df = pd.read_csv('dataset/7. S_m triangleright K_n.csv')
X = df[["n"]].to_numpy()
y = df["gamma"].to_numpy()

X, y = random_subset(X, y, 1)

original = run(X, y, 'S_m triangleright K_n')
cleaned = clean_constants(original)

print_result(original, cleaned)