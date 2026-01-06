from fastapi import APIRouter, Depends, HTTPException
from typing import List
from pydantic import BaseModel
from .utils.geoutils import compute_distance_matrix
from .ml.predict import get_predictor
from .ml.ga_optimizer import run_ga

router = APIRouter()

class Location(BaseModel):
    lat: float
    lon: float

class OptimizeRequest(BaseModel):
    locations: List[Location]
    start_index: int = 0

class OptimizeResponse(BaseModel):
    order: List[int]
    total_time_s: float

@router.post('/optimize', response_model=OptimizeResponse)
def optimize(req: OptimizeRequest):
    points = [(p.lat, p.lon) for p in req.locations]
    dist_mat = compute_distance_matrix(points)
    # generate time matrix using predictor
    pred = get_predictor()
    n = len(points)
    time_mat = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i==j: continue
            # derive hour and weekday heuristics; here we use placeholder values
            time_mat[i][j] = pred.predict_segment_time(dist_mat[i][j], hour_of_day=12, weekday=2, traffic_level=1)

    best_cost, best_route = run_ga(time_mat)
    # run_ga returns a tuple (cost, route)
    return OptimizeResponse(order=best_route, total_time_s=best_cost)