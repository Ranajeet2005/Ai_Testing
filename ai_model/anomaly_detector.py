from sklearn.ensemble import IsolationForest

def detect_anomaly(data):
    # Training data (normal behavior)
    train_data = [
        [1.2, 10],
        [1.3, 12],
        [1.1, 11],
        [1.4, 13]
    ]

    model = IsolationForest()
    model.fit(train_data)

    prediction = model.predict([data])

    if prediction[0] == -1:
        return "⚠️ Anomaly Detected (Bug Likely)"
    else:
        return "✅ Test Passed"