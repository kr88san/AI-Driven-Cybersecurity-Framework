# models/autoencoder_anomaly.py
from tensorflow.keras import layers, models

def autoencoder(input_dim):
    model = models.Sequential([
        layers.Dense(64, activation='relu', input_shape=(input_dim,)),
        layers.Dense(32, activation='relu'),
        layers.Dense(64, activation='relu'),
        layers.Dense(input_dim)
    ])
    model.compile(optimizer='adam', loss='mse')
    return model
