# evaluate.py

import os
import joblib
import numpy as np
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    roc_auc_score,
    log_loss
)

# ==========================================
# FEATURE ENGINEERING
# ==========================================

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

    df["contacted_before"] = np.where(
        df["previous"] > 0,
        "Yes",
        "No"
    )

    df["total_contacts"] = (
        df["campaign"] +
        df["previous"]
    )

    df["long_call_flag"] = np.where(
        df["duration"] > 300,
        "Yes",
        "No"
    )

    df["loan_status"] = (
        df["housing"].astype(str).str.strip()
        + "_"
        +
        df["loan"].astype(str).str.strip()
    ).map({
        "no_no": "no loan",
        "yes_no": "housing loan",
        "no_yes": "personal loan",
        "yes_yes": "multiple loans"
    }).fillna("not specified")

    return df


# ==========================================
# PATH
# ==========================================

MODEL_PATH = "saved_models/best_model.pkl"

RESULT_DIR = "results"
os.makedirs(RESULT_DIR, exist_ok=True)

# ==========================================
# LOAD TEST
# ==========================================

test_df = pd.read_csv(
    "data/split/test.csv"
)

TARGET_COL = "y"

X_test = test_df.drop(
    columns=[TARGET_COL]
)

y_test = (
    test_df[TARGET_COL]
    .map({
        "no": 0,
        "yes": 1
    })
)

# ==========================================
# FEATURE ENGINEERING
# ==========================================

X_test = feature_engineering(X_test)

# ==========================================
# LOAD MODEL
# ==========================================

model = joblib.load(MODEL_PATH)

# ==========================================
# PREDICT
# ==========================================

y_pred = model.predict(X_test)

y_prob = model.predict_proba(X_test)[:, 1]

# ==========================================
# SAVE
# ==========================================

np.save(
    "results/rf_label.npy",
    np.array(y_test)
)

np.save(
    "results/rf_preds.npy",
    np.array(y_pred)
)

np.save(
    "results/rf_probs.npy",
    np.array(y_prob)
)

# ==========================================
# METRICS
# ==========================================

acc = accuracy_score(
    y_test,
    y_pred
)

precision = precision_score(
    y_test,
    y_pred
)

recall = recall_score(
    y_test,
    y_pred
)

f1 = f1_score(
    y_test,
    y_pred
)

auc = roc_auc_score(
    y_test,
    y_prob
)

loss = log_loss(
    y_test,
    y_prob
)

cm = confusion_matrix(
    y_test,
    y_pred
)

# ==========================================
# PRINT
# ==========================================

print("\n" + "="*60)
print("RANDOM FOREST TEST RESULT")
print("="*60)

print(f"Accuracy   : {acc:.6f}")
print(f"Precision  : {precision:.6f}")
print(f"Recall     : {recall:.6f}")
print(f"F1 Score   : {f1:.6f}")
print(f"ROC AUC    : {auc:.6f}")
print(f"Log Loss   : {loss:.6f}")

print("\nConfusion Matrix")
print(cm)

print("\nClassification Report")
print(
    classification_report(
        y_test,
        y_pred
    )
)

print("\nSaved Files")
print("results/rf_label.npy")
print("results/rf_preds.npy")
print("results/rf_probs.npy")

print("\nDONE")