from fastapi import APIRouter
from athena import query

router = APIRouter(prefix="/seasonality", tags=["seasonality"])


@router.get("/weather-and-arrivals")
def get_weather_and_arrivals():
    sql = """
        SELECT
            w.city,
            w.date,
            w.temp_max_c,
            w.temp_min_c,
            w.precipitation_mm,
            w.windspeed_kmh,
            w.tourism_weather_score
        FROM atlasiq_dev.mart_weather_by_city w
        ORDER BY w.city, w.date
    """
    return query(sql)


@router.get("/arrivals-by-year")
def get_arrivals_for_seasonality():
    sql = """
        SELECT
            year,
            arrivals,
            growth_pct
        FROM atlasiq_dev.mart_arrivals_by_year
        ORDER BY year
    """
    return query(sql)