# preprocessing/preprocess_network.py
import pandas as pd
from sklearn.preprocessing import StandardScaler

def preprocess_network_data(path):
    df = pd.read_csv(path)
    df = df.dropna()

    X = df.drop('label', axis=1)
    y = df['label']

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, y
