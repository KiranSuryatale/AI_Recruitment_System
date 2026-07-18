def split_data(data):

    X = data[["Experience",
              "Python",
              "SQL",
              "MachineLearning"]]

    y = data["Selected"]

    return X, y