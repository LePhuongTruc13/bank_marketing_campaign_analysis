import joblib
import pandas as pd
import numpy as np

# ==================================================
# LOAD MODEL
# ==================================================

model = joblib.load("saved_models/best_model.pkl")
FEATURE_COLUMNS = joblib.load("saved_models/columns.pkl")

# ==================================================
# FEATURE ENGINEERING
# ==================================================

def feature_engineering(df):

    df = df.copy()

    # age_group
    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 30, 60, 100],
        labels=["Young", "Adult", "Senior"]
    )

    # customer_type
    df["customer_type"] = np.select(
        [
            df["job"].isin([
                "admin.",
                "technician",
                "management"
            ]),

            df["job"].isin([
                "blue-collar",
                "services",
                "housemaid"
            ]),

            df["job"].isin([
                "entrepreneur",
                "self-employed"
            ]),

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

    # contacted_before
    df["contacted_before"] = np.where(
        df["previous"] > 0,
        "Yes",
        "No"
    )

    # total_contacts
    df["total_contacts"] = (
        df["campaign"] +
        df["previous"]
    )

    # long_call_flag
    df["long_call_flag"] = np.where(
        df["duration"] > 300,
        "Yes",
        "No"
    )

    # loan_status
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


# ==================================================
# PREDICT
# ==================================================

def predict_customer(data):

    # ==========================================
    # RAW INPUT
    # ==========================================

    data = data.copy()

    # convert numeric fields
    data["age"] = int(data["age"])
    data["duration"] = int(data["duration"])
    data["campaign"] = int(data["campaign"])
    data["pdays"] = int(data["pdays"])
    data["previous"] = int(data["previous"])
    df = pd.DataFrame([data])

    # ==========================================
    # FEATURE ENGINEERING
    # ==========================================

    df = feature_engineering(df)

    age_group = str(df["age_group"].iloc[0])

    customer_type = str(
        df["customer_type"].iloc[0]
    )

    # ==========================================
    # ALIGN TRAIN COLUMNS
    # ==========================================

    df = df.reindex(
        columns=FEATURE_COLUMNS,
        fill_value=0
    )

    # ==========================================
    # MODEL PREDICTION
    # ==========================================

    pred = model.predict(df)[0]

    prob = model.predict_proba(df)[0]

    probability = float(
        prob[1] * 100
    )

    prediction = (
        "YES"
        if pred == 1
        else "NO"
    )

    # ==========================================
    # OPPORTUNITY LEVEL
    # ==========================================

    if probability >= 80:

        opportunity = "VERY HIGH"

    elif probability >= 60:

        opportunity = "HIGH"

    elif probability >= 40:

        opportunity = "MEDIUM"

    else:

        opportunity = "LOW"

    # ========================================== 
    # OPPORTUNITY MESSAGE 
    # ========================================== 

    if opportunity == "VERY HIGH": 
        opportunity_message = ( "This customer belongs to a very high conversion potential segment." ) 
    elif opportunity == "HIGH": 
        opportunity_message = ( "This customer belongs to a high conversion potential segment." ) 
    elif opportunity == "MEDIUM": 
        opportunity_message = ( "This customer shows moderate conversion potential." ) 
    else: 
        opportunity_message = ( "This customer currently has low conversion potential." )

    # ==========================================
    # PREDICTION TEXT
    # ==========================================

    if prediction == "YES":

        prediction_text = (
            "Customer is likely to subscribe "
            "to a term deposit product."
        )

    else:

        prediction_text = (
            "Customer is unlikely to subscribe "
            "to a term deposit product."
        )
    # ==========================================
    # PREDICTION TEXT
    # ==========================================
    if opportunity == "VERY HIGH":

        recommendation_text = (
            "This customer demonstrates a strong likelihood of subscribing to a term deposit product."
        )

    elif opportunity == "HIGH":

        recommendation_text = (
            "This customer shows promising conversion potential and should be contacted soon."
        )

    elif opportunity == "MEDIUM":

        recommendation_text = (
            "This customer may be interested but requires further engagement."
        )

    else:

        recommendation_text = (
            "This customer currently shows limited conversion potential."
        )

    # ==========================================
    # RECOMMENDATION
    # ==========================================

    if opportunity == "VERY HIGH":

        recommendation = [
            "Prioritize this lead for follow-up",
            "Offer premium deposit packages",
            "Schedule a personalized consultation",
            "Maintain contact through the preferred channel"
        ]

    elif opportunity == "HIGH":

        recommendation = [
            "Contact customer within a few days",
            "Offer standard term deposit packages",
            "Send promotional information",
            "Monitor engagement level"
        ]

    elif opportunity == "MEDIUM":

        recommendation = [
            "Include customer in marketing campaigns",
            "Provide additional product information",
            "Schedule future follow-up"
        ]

    else:

        recommendation = [
            "Low priority for immediate follow-up",
            "Keep customer in nurturing campaigns",
            "Monitor future interactions"
        ]

    # ==========================================
    # FACTORS
    # ==========================================

    factors = []

    age = int(data["age"])

    campaign = int(data["campaign"])

    previous = int(data["previous"])

    if data["poutcome"] == "success":

        factors.append(
            "Previous Outcome = Success"
        )

    if data["loan"] == "no":

        factors.append(
            "No Personal Loan"
        )

    if data["housing"] == "no":

        factors.append(
            "No Housing Loan"
        )

    if data["contact"] == "cellular":

        factors.append(
            "Contact Type = Cellular"
        )

    if age >= 50:

        factors.append(
            f"Age = {age}"
        )

    if campaign <= 2:

        factors.append(
            f"Campaign Contacts = {campaign}"
        )

    if previous > 0:

        factors.append(
            f"Previous Contacts = {previous}"
        )

    if len(factors) == 0:

        factors.append(
            "General customer profile"
        )

    # ==========================================
    # CUSTOMER SUMMARY
    # ==========================================

    summary = {

        "age": age,

        "job": data["job"],

        "marital": data["marital"],

        "education": data["education"],

        "housing": data["housing"],

        "loan": data["loan"],

        "contact": data["contact"],

        "month": data["month"],

        "campaign": campaign,

        "previous": previous,

        "poutcome": data["poutcome"]
    }

    # ==========================================
    # RETURN
    # ==========================================

    return {

        "prediction": prediction,

        "prediction_text": prediction_text,

        "probability": round(
            probability,
            2
        ),

        "opportunity": opportunity,

        "opportunity_message":  opportunity_message,
        
        "recommendation_text": recommendation_text,

        "recommendation": recommendation,

        "factors": factors,

        "summary": summary,

        "age_group": age_group,

        "customer_type": customer_type
    }


# ==================================================
# TEST
# ==================================================

if __name__ == "__main__":

    sample = {

        "age": 35,

        "job": "admin.",

        "marital": "married",

        "education": "university.degree",

        "default": "no",

        "housing": "yes",

        "loan": "no",

        "contact": "cellular",

        "month": "may",

        "day_of_week": "mon",

        "duration": 200,

        "campaign": 1,

        "pdays": 999,

        "previous": 0,

        "poutcome": "nonexistent"
    }

    result = predict_customer(sample)

    print("\n================ RESULT ================")
    print(result)