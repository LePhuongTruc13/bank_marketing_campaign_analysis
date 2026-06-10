import os
import pandas as pd
from sklearn.model_selection import train_test_split

# ================= CONFIG =================
INPUT_CSV = "data/final/bank_final.csv"
OUTPUT_DIR = "data/split"

TARGET_COL = "y"

RANDOM_STATE = 42

TRAIN_RATIO = 0.7
VAL_RATIO = 0.15
TEST_RATIO = 0.15

MIN_SAMPLES_PER_CLASS = 2

os.makedirs(OUTPUT_DIR, exist_ok=True)


# ================= UTIL =================
def print_distribution(df, name):
    print(f"\n{name} distribution:")
    print(df[TARGET_COL].value_counts())


def remove_too_rare_classes(df, min_samples=2):
    counts = df[TARGET_COL].value_counts()
    valid_classes = counts[counts >= min_samples].index

    filtered = df[df[TARGET_COL].isin(valid_classes)].copy()

    print(f"\nRemoved {len(df) - len(filtered)} samples from rare classes (<{min_samples})")
    print(f"Remaining classes: {filtered[TARGET_COL].nunique()}")

    return filtered


def check_data(df):
    if TARGET_COL not in df.columns:
        raise ValueError(f"Missing target column: {TARGET_COL}")

    print("\nColumns in dataset:")
    print(df.columns.tolist())


# ================= MAIN =================
def main():
    print("Loading dataset...")
    df = pd.read_csv(INPUT_CSV)

    check_data(df)

    print(f"\nTotal samples: {len(df)}")
    print(f"Total classes: {df[TARGET_COL].nunique()}")

    print_distribution(df, "FULL")

    # ===== Step 1: Remove rare classes =====
    df = remove_too_rare_classes(df, MIN_SAMPLES_PER_CLASS)

    # ===== Step 2: Split train vs temp =====
    temp_ratio = VAL_RATIO + TEST_RATIO

    train_df, temp_df = train_test_split(
        df,
        test_size=temp_ratio,
        stratify=df[TARGET_COL],
        random_state=RANDOM_STATE
    )

    # ===== Step 3: Split temp -> val/test =====
    val_df, test_df = train_test_split(
        temp_df,
        test_size=TEST_RATIO / temp_ratio,
        stratify=temp_df[TARGET_COL],
        random_state=RANDOM_STATE
    )

    # ===== SAVE =====
    train_path = os.path.join(OUTPUT_DIR, "train.csv")
    val_path = os.path.join(OUTPUT_DIR, "validation.csv")
    test_path = os.path.join(OUTPUT_DIR, "test.csv")

    train_df.to_csv(train_path, index=False)
    val_df.to_csv(val_path, index=False)
    test_df.to_csv(test_path, index=False)

    # ===== SUMMARY =====
    print("\n================ SPLIT SUMMARY ================")
    print(f"Train      : {len(train_df)} ({len(train_df)/len(df):.2%})")
    print(f"Validation : {len(val_df)} ({len(val_df)/len(df):.2%})")
    print(f"Test       : {len(test_df)} ({len(test_df)/len(df):.2%})")

    print_distribution(train_df, "TRAIN")
    print_distribution(val_df, "VALIDATION")
    print_distribution(test_df, "TEST")

    print("\nSaved to:", OUTPUT_DIR)


if __name__ == "__main__":
    main()