# This file is to train model 

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

def train_model(df):
    """Train a RandomForest model on the mental health dataset"""
    
    # Separate the data into independent and dependent variables
    X = df.drop(columns=["Do you have Depression?", "Timestamp"])
    y = df["Do you have Depression?"]

    # Divide data into numerical and categorical columns
    num_col = X.select_dtypes(include=["number"]).columns
    cat_col = X.select_dtypes(include=["object", "category"]).columns

    # Pipeline for numerical data
    num_pipeline = Pipeline(
        steps=[
            ("impute", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ]
    )

    # Pipeline for categorical data
    cat_pipeline = Pipeline(
        steps=[
            ("impute", SimpleImputer(strategy="most_frequent")),
            ("encoding", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
        ]
    )

    # Combine pipelines using ColumnTransformer
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", num_pipeline, num_col),
            ("cat", cat_pipeline, cat_col)
        ]
    )

    # Split data into 80% training and 20% testing
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=0
    )

    # Create the complete pipeline
    model_pipeline = Pipeline(
        steps=[
            ("preprocessing", preprocessor),
            ("model", RandomForestClassifier(n_estimators=100, random_state=0))
        ]
    )

    # Train the model
    model_pipeline.fit(X_train, y_train)
    
    # Evaluate the model
    train_score = model_pipeline.score(X_train, y_train)
    test_score = model_pipeline.score(X_test, y_test)
    
    print(f"✓ Training accuracy: {train_score:.4f}")
    print(f"✓ Testing accuracy: {test_score:.4f}")
    
    return model_pipeline