import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

FEAT_FILE = "features/features.csv"
MODEL_DIR = "models"
os.makedirs(MODEL_DIR, exist_ok=True)

def main():
    df = pd.read_csv(FEAT_FILE)

    X = df.drop("label", axis=1)
    y = df["label"]

    # Split for testing accuracy
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Random Forest model
    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=42
    )

    model.fit(X_train, y_train)

    acc = model.score(X_test, y_test)
    print(f"[✓] Model accuracy: {acc*100:.2f}%")

    # Save model
    out_path = f"{MODEL_DIR}/human_detector.pkl"
    joblib.dump(model, out_path)
    print(f"[+] Model saved to: {out_path}")

if __name__ == "__main__":
    main()
