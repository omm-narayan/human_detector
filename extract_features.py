import pandas as pd
import numpy as np
import os

SESS_DIR = "sessions"
FEAT_DIR = "features"

os.makedirs(FEAT_DIR, exist_ok=True)

def extract_one(csv_path):
    df = pd.read_csv(csv_path)

    values = df["value"].values

    # Basic statistics on digital micro-motion signal
    mean_val = np.mean(values)
    std_val = np.std(values)
    min_val = np.min(values)
    max_val = np.max(values)
    transitions = np.sum(np.abs(np.diff(values)))  # number of 0↔1 changes

    return {
        "mean": mean_val,
        "std": std_val,
        "min": min_val,
        "max": max_val,
        "transitions": transitions
    }

def main():
    feature_rows = []

    for file in os.listdir(SESS_DIR):
        path = os.path.join(SESS_DIR, file)0

        label = 1 if "human" in file else 0

        feats = extract_one(path)
        feats["label"] = label
        feature_rows.append(feats)

        print(f"[+] Extracted: {file}")

    df = pd.DataFrame(feature_rows)
    out_path = f"{FEAT_DIR}/features.csv"
    df.to_csv(out_path, index=False)
    print(f"[✓] Features saved to {out_path}")

if __name__ == "__main__":
    main()
