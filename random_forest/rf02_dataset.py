import pandas as pd
import numpy as np


TARGET_COL = "y"


def feature_engineering(df):

    df = df.copy()

    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 30, 60, 100],
        labels=["Young", "Adult", "Senior"]
    )

    df["customer_type"] = np.select(
        [
            df["job"].isin(
                ["admin.", "technician", "management"]
            ),

            df["job"].isin(
                ["blue-collar", "services", "housemaid"]
            ),

            df["job"].isin(
                ["entrepreneur", "self-employed"]
            ),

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
        + df["loan"].astype(str).str.strip()
    ).map(
        {
            "no_no": "no loan",
            "yes_no": "housing loan",
            "no_yes": "personal loan",
            "yes_yes": "multiple loans"
        }
    ).fillna("not specified")

    return df


def load_data():

    train_df = pd.read_csv(
        "data/split/train.csv"
    )

    val_df = pd.read_csv(
        "data/split/validation.csv"
    )

    test_df = pd.read_csv(
        "data/split/test.csv"
    )

    X_train = train_df.drop(
        columns=[TARGET_COL]
    )

    X_val = val_df.drop(
        columns=[TARGET_COL]
    )

    X_test = test_df.drop(
        columns=[TARGET_COL]
    )

    y_train = train_df[TARGET_COL].map(
        {
            "no": 0,
            "yes": 1
        }
    )

    y_val = val_df[TARGET_COL].map(
        {
            "no": 0,
            "yes": 1
        }
    )

    y_test = test_df[TARGET_COL].map(
        {
            "no": 0,
            "yes": 1
        }
    )

    X_train = feature_engineering(X_train)
    X_val = feature_engineering(X_val)
    X_test = feature_engineering(X_test)

    return (
        X_train,
        y_train,
        X_val,
        y_val,
        X_test,
        y_test
    )