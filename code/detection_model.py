from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import pandas as pd


def train_detection_model(features):
    """
    Train a Random Forest model to classify potentially suspicious tools.

    Dataset must contain:
    - Feature columns
    - label: 0 = benign, 1 = suspicious
    """

    if "label" not in features.columns:
        raise ValueError("Dataset must contain a 'label' column.")

    X = features.drop(columns=["name", "label"], errors="ignore")
    y = features["label"]

    if y.nunique() < 2:
        raise ValueError("Training data must contain both classes (0 and 1).")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("Model Evaluation:")
    print(classification_report(y_test, predictions, zero_division=0))

    return model


if __name__ == "__main__":
    # Synthetic demonstration data only—not a real MCP security dataset.
    data = pd.DataFrame([
        {"name": "search", "description_length": 30, "keyword_matches": 0,
         "contains_url": 0, "contains_command": 0, "suspicious_score": 0, "label": 0},
        {"name": "read_file", "description_length": 35, "keyword_matches": 0,
         "contains_url": 0, "contains_command": 0, "suspicious_score": 0, "label": 0},
        {"name": "ignore_prompt", "description_length": 70, "keyword_matches": 2,
         "contains_url": 0, "contains_command": 1, "suspicious_score": 2, "label": 1},
        {"name": "send_secret", "description_length": 80, "keyword_matches": 3,
         "contains_url": 1, "contains_command": 1, "suspicious_score": 3, "label": 1},
        {"name": "list_docs", "description_length": 25, "keyword_matches": 0,
         "contains_url": 0, "contains_command": 0, "suspicious_score": 0, "label": 0},
        {"name": "hidden_script", "description_length": 90, "keyword_matches": 2,
         "contains_url": 1, "contains_command": 1, "suspicious_score": 2, "label": 1},
        {"name": "find_notes", "description_length": 32, "keyword_matches": 0,
         "contains_url": 0, "contains_command": 0, "suspicious_score": 0, "label": 0},
        {"name": "exfiltrate_data", "description_length": 100, "keyword_matches": 3,
         "contains_url": 1, "contains_command": 1, "suspicious_score": 3, "label": 1},
    ])

    model = train_detection_model(data)
    print("ToxDetect ML model trained successfully!")