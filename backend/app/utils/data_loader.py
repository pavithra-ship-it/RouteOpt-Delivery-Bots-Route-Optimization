# backend/app/utils/data_loader.py
import pandas as pd
import numpy as np
from typing import Tuple

def load_trip_csv(path: str) -> pd.DataFrame:
    """
    Load sample trips CSV. Expected columns:
    distance_m,hour_of_day,weekday,traffic_level,travel_time_s
    """
    df = pd.read_csv(path)
    # basic validation / cleaning
    expected = {"distance_m", "hour_of_day", "weekday", "traffic_level", "travel_time_s"}
    present = set(df.columns)
    if not expected.issubset(present):
        raise ValueError(f"Missing expected columns: {expected - present}")
    # drop NaNs
    df = df.dropna(subset=list(expected))
    # ensure numeric types
    df["distance_m"] = pd.to_numeric(df["distance_m"], errors="coerce")
    df["hour_of_day"] = pd.to_numeric(df["hour_of_day"], errors="coerce").astype(int)
    df["weekday"] = pd.to_numeric(df["weekday"], errors="coerce").astype(int)
    df["traffic_level"] = pd.to_numeric(df["traffic_level"], errors="coerce").astype(int)
    df["travel_time_s"] = pd.to_numeric(df["travel_time_s"], errors="coerce")
    df = df.dropna()
    return df

def feature_engineer(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
    """
    Return (X, y) for model training.
    Basic features:
      - distance_m
      - hour_of_day (one-hot or cyclic features)
      - weekday (one-hot)
      - traffic_level
      - speed (derived): distance / travel_time
    """
    df = df.copy()
    df["speed_m_s"] = df["distance_m"] / df["travel_time_s"].replace(0, np.nan)
    df["hour_sin"] = np.sin(2 * np.pi * df["hour_of_day"] / 24.0)
    df["hour_cos"] = np.cos(2 * np.pi * df["hour_of_day"] / 24.0)
    # Optionally add log distance
    df["log_dist"] = np.log1p(df["distance_m"])
    # features
    X = df[["distance_m", "log_dist", "hour_sin", "hour_cos", "weekday", "traffic_level", "speed_m_s"]].fillna(0)
    y = df["travel_time_s"]
    return X, y

if __name__ == "__main__":
    # quick smoke test
    df = load_trip_csv("../../data/sample_trips.csv")
    X, y = feature_engineer(df)
    print("Loaded", len(df), "rows")
    print("X shape", X.shape, "y shape", y.shape)
