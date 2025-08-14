# simple_ml_model.py
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# -----------------------
# 1. Sample Dataset
# -----------------------
# Age, Salary, Buy (1 = Yes, 0 = No)
data = [
    [22, 20000, 0],
    [25, 25000, 0],
    [28, 30000, 0],
    [35, 50000, 1],
    [40, 60000, 1],
    [45, 80000, 1],
    [23, 22000, 0],
    [36, 55000, 1],
    [50, 90000, 1],
    [48, 85000, 1]
]

# Separate features (X) and target (y)
X = [row[:2] for row in data]
y = [row[2] for row in data]

# -----------------------
# 2. Split Data
# -----------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# -----------------------
# 3. Create & Train Model
# -----------------------
model = LogisticRegression()
model.fit(X_train, y_train)

# -----------------------
# 4. Make Predictions
# -----------------------
y_pred = model.predict(X_test)

# -----------------------
# 5. Evaluate Model
# -----------------------
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy*100:.2f}%")

# -----------------------
# 6. Test with New Data
# -----------------------
new_data = [[30, 40000], [42, 70000]]
predictions = model.predict(new_data)

for i, pred in enumerate(predictions):
    decision = "will buy" if pred == 1 else "will not buy"
    print(f"Person {i+1} {decision} the product.")
