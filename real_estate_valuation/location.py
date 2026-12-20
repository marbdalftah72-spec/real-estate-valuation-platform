"""Location scoring."""
from .utils import haversine_km, clamp, weighted_average
__all__=["haversine_km","amenity_score","location_score","walkability_band"]

def amenity_score(distances_km):
    """distances to amenities -> 0..100, closer is better."""
    if not distances_km: return 0.0
    scores=[clamp(100 - d*18, 0, 100) for d in distances_km]
    return sum(scores)/len(scores)

def location_score(school=50, transit=50, safety=50, amenities=50, employment=50):
    weights=[0.25,0.2,0.25,0.15,0.15]
    return weighted_average([school,transit,safety,amenities,employment], weights)

def walkability_band(score):
    return "excellent" if score>=85 else "good" if score>=65 else "fair" if score>=40 else "poor"

def nearest(lat, lon, points):
    """points: list of dicts with lat/lon/name -> closest dict with distance_km."""
    best=None
    for p in points:
        d=haversine_km(lat,lon,p["lat"],p["lon"])
        if best is None or d<best["distance_km"]: best={**p,"distance_km":d}
    return best
