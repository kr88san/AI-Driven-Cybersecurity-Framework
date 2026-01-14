# models/random_forest_intrusion.py
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

def rf_model(X_train, X_test, y_train, y_test):
    model = RandomForestClassifier(n_estimators=100)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    print(classification_report(y_test, preds))
