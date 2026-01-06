import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import joblib

# sample training pipeline

def load_data(path='../../data/sample_trips.csv'):
    df = pd.read_csv(path)
    return df


def feature_engineer(df):
    # assume df has columns: distance_m, hour_of_day, weekday, traffic_level, travel_time_s
    X = df[['distance_m','hour_of_day','weekday','traffic_level']]
    y = df['travel_time_s']
    return X, y


def train(path='../../data/sample_trips.csv', out='models/xgb_time_predictor.joblib'):
    df = load_data(path)
    X, y = feature_engineer(df)
    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)
    model = xgb.XGBRegressor(n_estimators=200, max_depth=6, learning_rate=0.05)
    model.fit(X_train, y_train, eval_set=[(X_val, y_val)], early_stopping_rounds=20, verbose=False)
    preds = model.predict(X_val)
    print('RMSE:', mean_squared_error(y_val, preds, squared=False))
    joblib.dump(model, out)
    return model

if __name__ == '__main__':
    train()