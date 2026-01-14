# run_project.py
from preprocessing.preprocess_network import preprocess_network_data
from models.svm_intrusion import svm_model

X, y = preprocess_network_data("datasets/intrusion_detection/UNSW_NB15.csv")
svm_model(X, y)
