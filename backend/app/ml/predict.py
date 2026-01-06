import joblib
import numpy as np

MODEL_PATH = 'models/xgb_time_predictor.joblib'

class TimePredictor:
    def __init__(self, model_path=MODEL_PATH):
        self.model = joblib.load(model_path)

    def predict_segment_time(self, distance_m, hour_of_day, weekday, traffic_level):
        X = np.array([[distance_m, hour_of_day, weekday, traffic_level]])
        pred = self.model.predict(X)[0]
        return max(pred, 1.0)

# module-level predictor
_predictor = None

def get_predictor():
    global _predictor
    if _predictor is None:
        _predictor = TimePredictor()
    return _predictor