# Train and save the model

from data.load_data import load_data
from model.train_model import train_model
import joblib
import os

def train_and_save():
    """Load data, train model, and save it"""
    
    try:
        print("📊 Loading dataset...")
        df = load_data()
        print(f"✓ Dataset loaded successfully! Shape: {df.shape}")

        print("\n🧠 Training model...")
        model = train_model(df)
        print("✓ Model trained successfully!")

        # Save the model in the backend root directory
        model_path = os.path.join(os.path.dirname(__file__), "mental_health.pkl")
        joblib.dump(model, model_path)
        print(f"\n✓ Model saved successfully at: {model_path}")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        raise

if __name__ == "__main__":
    train_and_save()