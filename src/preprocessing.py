import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer

def preprocess_data(X):
    numeric_cols = X.select_dtypes(include="number").columns
    categorical_cols = X.select_dtypes(exclude="number").columns

    numeric_pipeline = StandardScaler()
    categorical_pipeline = OneHotEncoder(handle_unknown="ignore")

    preprocessor = ColumnTransformer([
        ("num", numeric_pipeline, numeric_cols),
        ("cat", categorical_pipeline, categorical_cols)
    ])

    return preprocessor.fit_transform(X)
