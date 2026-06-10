import os
import joblib
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, log_loss

# ================= LOAD DATA =================

train_df = pd.read_csv("data/split/train.csv")
val_df   = pd.read_csv("data/split/validation.csv")

TARGET_COL = "y"

X_train = train_df.drop(columns=[TARGET_COL]).copy()
X_val   = val_df.drop(columns=[TARGET_COL]).copy()

y_train = train_df[TARGET_COL].map({"no": 0, "yes": 1})
y_val   = val_df[TARGET_COL].map({"no": 0, "yes": 1})

# ================= FEATURE ENGINEERING =================

def feature_engineering(df):
    df = df.copy()

    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 30, 60, 100],
        labels=["Young", "Adult", "Senior"]
    )

    df["customer_type"] = np.select(
        [
            df["job"].isin(["admin.", "technician", "management"]),
            df["job"].isin(["blue-collar", "services", "housemaid"]),
            df["job"].isin(["entrepreneur", "self-employed"]),
            df["job"] == "student",
            df["job"] == "retired",
            df["job"] == "unemployed"
        ],
        [
            "Professional",
            "Worker",
            "Business Owner",
            "Student",
            "Retired",
            "Unemployed"
        ],
        default="Other"
    )

    df["contacted_before"] = np.where(df["previous"] > 0, "Yes", "No")
    df["total_contacts"]   = df["campaign"] + df["previous"]
    df["long_call_flag"]   = np.where(df["duration"] > 300, "Yes", "No")

    df["loan_status"] = (
        df["housing"].astype(str).str.strip() + "_" +
        df["loan"].astype(str).str.strip()
    ).map({
        "no_no": "no loan",
        "yes_no": "housing loan",
        "no_yes": "personal loan",
        "yes_yes": "multiple loans"
    }).fillna("not specified")

    return df

# apply feature engineering
X_train = feature_engineering(X_train)
X_val   = feature_engineering(X_val)

# ================= COLUMNS =================

cat_cols = X_train.select_dtypes(include=["object", "category"]).columns.tolist()
num_cols = [c for c in X_train.columns if c not in cat_cols]

# ================= PREPROCESS =================

preprocess = ColumnTransformer([
    ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
    ("num", "passthrough", num_cols)
])

# ================= OUTPUT =================

os.makedirs("saved_models", exist_ok=True)
os.makedirs("results", exist_ok=True)

# ================= STORAGE =================

results = []
best_acc = 0
best_model = None

# ================= TRAIN LOOP =================

for seed in range(50):

    model = RandomForestClassifier(
        random_state=seed,
        n_jobs=-1
    )

    pipeline = Pipeline([
        ("preprocess", preprocess),
        ("model", model)
    ])

    pipeline.fit(X_train, y_train)

    # ================= PRED =================
    train_pred = pipeline.predict(X_train)
    val_pred   = pipeline.predict(X_val)

    train_prob = pipeline.predict_proba(X_train)
    val_prob   = pipeline.predict_proba(X_val)

    # ================= METRICS =================
    train_acc = accuracy_score(y_train, train_pred)
    val_acc   = accuracy_score(y_val, val_pred)

    train_loss = log_loss(y_train, train_prob)
    val_loss   = log_loss(y_val, val_prob)

    # ================= SAVE LOG =================
    results.append({
        "seed": seed,
        "train_acc": train_acc,
        "train_loss": train_loss,
        "val_acc": val_acc,
        "val_loss": val_loss
    })

    print(
        f"Seed {seed:02d} | "
        f"Train Acc {train_acc:.4f} | Train Loss {train_loss:.4f} | "
        f"Val Acc {val_acc:.4f} | Val Loss {val_loss:.4f}"
    )

    # ================= SAVE BEST =================
    if val_acc > best_acc:
        best_acc = val_acc
        best_model = pipeline
        joblib.dump(best_model, "saved_models/best_model.pkl")

# ================= SAVE RESULTS =================

df_results = pd.DataFrame(results)
df_results.to_csv("results/training_log.csv", index=False)

np.save("results/train_acc.npy", df_results["train_acc"])
np.save("results/train_loss.npy", df_results["train_loss"])
np.save("results/val_acc.npy", df_results["val_acc"])
np.save("results/val_loss.npy", df_results["val_loss"])

print("\n==================== DONE ====================")
print("Best Val Acc:", best_acc)
print("Saved model: saved_models/best_model.pkl")