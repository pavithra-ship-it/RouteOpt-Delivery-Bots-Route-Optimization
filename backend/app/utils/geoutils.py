from geopy.distance import geodesic

def haversine(a, b):
    """a and b are (lat, lon)"""
    return geodesic(a, b).meters

def compute_distance_matrix(points):
    n = len(points)
    mat = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i==j: continue
            mat[i][j] = haversine(points[i], points[j])
    return mat