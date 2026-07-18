from data_loader import load_data
from preprocessing import split_data
from model import train_model
from prediction import predict

data = load_data()

X, y = split_data(data)

model = train_model(X, y)

while True:

    print("\n")
    print("="*40)
    print("AI RECRUITMENT SYSTEM")
    print("="*40)

    print("1. Show Dataset")
    print("2. Train Model")
    print("3. Predict Candidate")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        print(data)

    elif choice == "2":
        model = train_model(X, y)

    elif choice == "3":
        predict()

    elif choice == "4":
        print("Thank You...")
        break

    else:
        print("Invalid Choice")