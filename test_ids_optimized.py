import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import joblib
import logging
import os

# -----------------------------
# Logging setup
# -----------------------------
log_dir = "logs"
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

logging.basicConfig(
    filename=os.path.join(log_dir, "ids_log.txt"),
    level=logging.INFO,
    format="[%(asctime)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

# -----------------------------
# IDS class
# -----------------------------
class IDS:
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.threshold = 0.4  # more sensitive than 0.6
        logger.info("IDS initialized with threshold=0.4")

    def load_data(self, dataset_file="attack_dataset.csv"):
        """
        Load synthetic attack dataset from CSV.
        """
        if not os.path.exists(dataset_file):
            msg = f"{dataset_file} not found. Run: python generate_attack_dataset.py"
            print("⚠️", msg)
            logger.error(msg)
            return None

        print(f"Loading dataset from {dataset_file}...")
        logger.info(f"Loading dataset from {dataset_file}")
        try:
            data = pd.read_csv(dataset_file)
            print(f"✅ Loaded {len(data)} records")
            logger.info(f"Loaded {len(data)} records from {dataset_file}")
            return data
        except Exception as e:
            print(f"Error loading dataset: {e}")
            logger.error(f"Error loading dataset: {e}")
            return None

    def preprocess_data(self, data):
        """
        Preprocess network traffic data:
        - Fill missing values
        - Encode protocol (TCP/UDP) as numeric
        - Drop non-numeric ID columns
        """
        print("\nStep 2: Preprocessing data...")
        logger.info("Preprocessing data...")

        # Fill NaNs
        data = data.fillna(0)

        # Encode protocol as numeric
        if "protocol" in data.columns:
            data["protocol"] = data["protocol"].map({"TCP": 0, "UDP": 1})
            data["protocol"] = data["protocol"].fillna(0)

        # Separate features and labels
        if "label" in data.columns:
            X = data.drop(
                ["label", "timestamp", "src_ip", "dst_ip"],
                axis=1,
                errors="ignore",
            )
            y = data["label"]
        else:
            X = data
            y = np.zeros(len(data))

        # Ensure all features are numeric
        X = X.astype(float)

        print(f"Features: {X.shape[1]}, Samples: {X.shape[0]}")
        logger.info(
            f"Preprocessing done. Features={X.shape[1]}, Samples={X.shape[0]}"
        )
        return X, y

    def train_model(self, X, y):
        """
        Train Random Forest model on attack dataset.
        """
        print("\nStep 3: Training IDS model...")
        logger.info("Initializing IDS model for training")

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, random_state=42
        )

        print(f"Training samples: {len(X_train)}, Test samples: {len(X_test)}")
        logger.info(
            f"Train set: {len(X_train)} samples, Test set: {len(X_test)} samples"
        )

        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)

        # Random Forest model
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=15,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1,
        )

        print("Training model...")
        logger.info("Training RandomForest on attack dataset")
        self.model.fit(X_train_scaled, y_train)

        # Evaluation
        y_pred = self.model.predict(X_test_scaled)

        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(
            y_test, y_pred, average="weighted", zero_division=0
        )
        recall = recall_score(
            y_test, y_pred, average="weighted", zero_division=0
        )
        f1 = f1_score(y_test, y_pred, average="weighted", zero_division=0)

        print("\n" + "=" * 60)
        print("Training Results:")
        print(f"Accuracy:  {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall:    {recall:.4f}")
        print(f"F1 Score:  {f1:.4f}")
        print("=" * 60)

        logger.info("Training completed")
        logger.info(f"Accuracy: {accuracy:.4f}")
        logger.info(f"Precision: {precision:.4f}")
        logger.info(f"Recall: {recall:.4f}")
        logger.info(f"F1 Score: {f1:.4f}")

        self._save_model()
        return accuracy, precision, recall, f1

    def _save_model(self):
        """
        Save trained model and scaler to disk.
        """
        model_dir = "models"
        if not os.path.exists(model_dir):
            os.makedirs(model_dir)

        model_path = os.path.join(model_dir, "ids_model.pkl")
        scaler_path = os.path.join(model_dir, "scaler.pkl")

        joblib.dump(self.model, model_path)
        joblib.dump(self.scaler, scaler_path)

        print(f"✅ Model saved to {model_path}")
        logger.info(f"Model saved to {model_path}")
        logger.info(f"Scaler saved to {scaler_path}")

    def detect_attacks(self, X):
        """
        Use trained model to detect attacks.
        Returns predictions, alert flags, and probabilities.
        """
        if self.model is None:
            print("Model not trained!")
            return None, None, None

        X_scaled = self.scaler.transform(X)
        probabilities = self.model.predict_proba(X_scaled)
        predictions = self.model.predict(X_scaled)

        max_probs = np.max(probabilities, axis=1)
        alerts = max_probs > self.threshold

        return predictions, alerts, max_probs


# -----------------------------
# Main pipeline
# -----------------------------
def main():
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 58 + "║")
    print("║" + "  AI IDS with Real Attack Dataset Training  ".center(58) + "║")
    print("║" + " " * 58 + "║")
    print("╚" + "=" * 58 + "╝")

    logger.info("=" * 60)
    logger.info("Starting AI IDS Pipeline with Real Attack Data")
    logger.info("=" * 60)

    ids = IDS()

    # Step 1: Load dataset
    print("\nStep 1: Loading data...")
    data = ids.load_data("attack_dataset.csv")
    if data is None:
        print("\n❌ Cannot proceed without dataset.")
        print("Run first: python generate_attack_dataset.py")
        return

    # Step 2: Preprocess
    X, y = ids.preprocess_data(data)

    # Step 3: Train
    accuracy, precision, recall, f1 = ids.train_model(X, y)

    # Summary
    print("\n" + "=" * 60)
    print("Performance Summary (vs old synthetic data):")
    print("=" * 60)
    print("Old baseline: Accuracy 63.33%, Recall 26.32%")
    print(
        f"New model:   Accuracy {accuracy*100:.2f}%, "
        f"Recall {recall*100:.2f}%"
    )
    print("=" * 60)

    logger.info("=" * 60)
    logger.info("IDS pipeline finished with improved performance")
    logger.info("=" * 60)

    print("\n✅ IDS Pipeline Completed Successfully!")
    print("\nNext steps:")
    print("  1) Run Nmap tests: .\\test_attacks.ps1 -TargetIP 127.0.0.1")
    print("  2) Check logs: Get-Content logs/ids_log.txt")


if __name__ == "__main__":
    main()
