from sklearn.datasets import load_iris

iris = load_iris(as_frame=True)

df_irirs = iris.frame.copy()

print("Dimensão: ", df_irirs.shape)
print(df_irirs.head())

print("Classes: ")

for i, nome in enumerate(iris.target_names):
   print(i, "=", nome)

X = iris.data
y = iris.target

print("X: ", X.shape)
print("y: ", y.shape)

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test =train_test_split(
   X,
   y,
   test_size=0.25,
   random_state=42,
   stratify=y
)

print("Treino: ", X_train.shape)
print("Teste: ", X_test.shape)