from sklearn.linear_model import LinearRegression
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier

#Linear Regression Example

"""X = [[1], [2], [3], [4], [5]]
y = [20, 40, 60, 80, 100]

model = LinearRegression()
model.fit(X, y)

Hours = float(input("Enter the number of hours studied: "))
predicted_score = model.predict([[Hours]])
print(f"Predicted score for {Hours} hours of study: {predicted_score[0]}")"""

#Logistic Regression Example

"""X = [[1], [2], [3], [4], [5]]
y = [0, 0, 1, 1, 1]

model = LogisticRegression()
model.fit(X, y)

Hours = float(input("Enter the number of hours studied: "))
predicted_probability = model.predict([[Hours]])[0]
if predicted_probability == 1:
    print(f"The student is likely to pass the exam after studying for {Hours} hours.")
else:
    print(f"The student is unlikely to pass the exam after studying for {Hours} hours.")"""


#KNN Example


"""X = [[180, 7],
     [200, 7.5],
     [230, 8],
     [280, 8.5],
     [300, 9],
     [330, 9.5]
]
y = [0, 0, 0, 1, 1, 1]  # 0: Not Fit, 1: Fit

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X, y)

weight = float(input("Enter the weight of the fruit (in grams): "))
size = float(input("Enter the height of the fruit (in cms): "))

predicted_class = model.predict([[weight, size]])[0]
if predicted_class == 1:
    print(f"The fruit with weight {weight} grams and height {size} cms is likely to be Orange.")
else:
    print(f"The fruit with weight {weight} grams and height {size} cms is likely to be Apple.")"""

#Decision Tree Example

X = [[7,2],
     [8,3],
     [9,8],
     [10,9],
]
y = [0, 0, 1, 1]  # 0: Not Fit, 1: Fit

model = DecisionTreeClassifier()
model.fit(X, y)

size = float(input("Enter the size of the fruit (in cms): "))
shade = float(input("Enter the shade of the fruit (1-10): "))

predicted_class = model.predict([[size, shade]])[0]
if predicted_class == 1:
    print(f"The fruit with size {size} cms and shade {shade} is likely to be Orange.")
else:
    print(f"The fruit with size {size} cms and shade {shade} is likely to be Apple.")