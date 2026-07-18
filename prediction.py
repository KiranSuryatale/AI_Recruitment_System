import pickle

def predict():

    model = pickle.load(open("saved_model.pkl","rb"))

    experience = int(input("Experience (Years): "))
    python = int(input("Python (1/0): "))
    sql = int(input("SQL (1/0): "))
    ml = int(input("Machine Learning (1/0): "))

    result = model.predict([[experience,
                             python,
                             sql,
                             ml]])

    if result[0] == 1:
        print("\nCandidate Selected")
    else:
        print("\nCandidate Rejected")