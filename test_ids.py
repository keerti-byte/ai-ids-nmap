"""Quick test script for the IDS system"""
import sys
sys.path.insert(0, 'src')

from data_loader import load_data, preprocess_data
from feature_extractor import extract_features
from model import IDSModel
from utils import log

print("Testing AI IDS System...")
print("-" * 50)

# Test 1: Data Loading
print("\n1. Testing data loading...")
data = load_data()
print(f"   ✓ Loaded {len(data)} records")
print(f"   Columns: {list(data.columns)}")

# Test 2: Preprocessing
print("\n2. Testing preprocessing...")
data = preprocess_data(data)
print(f"   ✓ Preprocessed data shape: {data.shape}")

# Test 3: Feature Extraction
print("\n3. Testing feature extraction...")
features, labels, scaler = extract_features(data)
print(f"   ✓ Features shape: {features.shape}")
print(f"   ✓ Labels shape: {labels.shape}")

# Test 4: Model Training (with smaller dataset for speed)
print("\n4. Testing model training (quick test)...")
# Use only first 200 samples for quick test
model = IDSModel(n_estimators=10)  # Fewer trees for speed
metrics = model.train(features[:200], labels[:200], test_size=0.3)
print(f"   ✓ Model trained!")
print(f"   Accuracy: {metrics['accuracy']:.4f}")

# Test 5: Model Save/Load
print("\n5. Testing model save/load...")
model.save("test_model.pkl")
print("   ✓ Model saved")

new_model = IDSModel()
new_model.load("test_model.pkl")
print("   ✓ Model loaded")

# Test 6: Predictions
print("\n6. Testing predictions...")
predictions = new_model.predict(features[:10])
print(f"   ✓ Made predictions: {predictions}")

print("\n" + "=" * 50)
print("All tests passed! ✓")
print("=" * 50)
