# Student Performance Prediction
# Module 6 - Codomax Internship

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# 1. Load the dataset
data = pd.read_csv("data/student_data.csv")

print("Dataset loaded successfully!")
print(f"Dataset shape: {data.shape}")


# 2. Separate input features and target
X = data.drop("final_score", axis=1)
y = data["final_score"]


# 3. Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print(f"Training samples: {len(X_train)}")
print(f"Testing samples: {len(X_test)}")


# 4. Create the Machine Learning model
model = LinearRegression()


# 5. Train the model
model.fit(X_train, y_train)

print("Model trained successfully!")


# 6. Make predictions
y_pred = model.predict(X_test)


# 7. Evaluate the model
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)


print("\nModel Evaluation")
print("----------------")
print(f"Mean Absolute Error: {mae:.2f}")
print(f"Mean Squared Error: {mse:.2f}")
print(f"R2 Score: {r2:.2f}")


# 8. Display actual vs predicted scores
results = pd.DataFrame({
    "Actual Score": y_test.values,
    "Predicted Score": y_pred.round(2)
})

print("\nActual vs Predicted Scores")
print(results)


# 9. Save the trained model
joblib.dump(model, "model/student_performance_model.joblib")

print("\nModel saved successfully!")
print("Location: model/student_performance_model.joblib")