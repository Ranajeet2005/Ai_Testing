from automation.test_runner import run_test
from ai_model.anomaly_detector import detect_anomaly

if __name__ == "__main__":
    print("Running AI Auto Testing...")

    data = run_test()
    result = detect_anomaly(data)

    print("Final Result:", result)