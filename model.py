from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import pickle

def train_model(X, y):

    x_train, x_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = LogisticRegression()

    model.fit(x_train, y_train)

    accuracy = model.score(x_test, y_test)

    print("Model Accuracy :", round(accuracy*100,2), "%")

    pickle.dump(model, open("saved_model.pkl","wb"))

    return model