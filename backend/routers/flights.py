from fastapi import APIRouter, Query
from typing import Optional, List
from athena import query

router = APIRouter(prefix="/flights", tags=["flights"])


@router.get("/origins")
def get_flight_origins(
    airports:   Optional[str] = Query(None, description="Comma-separated Moroccan airport IATAs or 'all'"),
    start_date: Optional[str] = Query(None),
    end_date:   Optional[str] = Query(None),
):
    airport_filter = ""
    if airports and airports.lower() != "all":
        iatas = "','".join(airports.split(","))
        airport_filter = f"AND moroccan_iata IN ('{iatas}')"

    date_filter = ""
    if start_date:
        date_filter += f"AND flight_date >= '{start_date}'"
    if end_date:
        date_filter += f"AND flight_date <= '{end_date}'"

    sql = f"""
        SELECT
            origin_iata,
            origin_airport,
            COUNT(*)                        AS total_flights,
            COUNT(DISTINCT airline_iata)    AS unique_airlines,
            COUNT(DISTINCT moroccan_iata)   AS airports_served
        FROM atlasiq_dev.stg_international_arrivals
        WHERE 1=1
          {airport_filter}
          {date_filter}
        GROUP BY origin_iata, origin_airport
        ORDER BY total_flights DESC
    """
    return query(sql)


@router.get("/by-airport")
def get_flights_by_airport(
    start_date: Optional[str] = Query(None),
    end_date:   Optional[str] = Query(None),
):
    date_filter = ""
    if start_date:
        date_filter += f"AND flight_date >= '{start_date}'"
    if end_date:
        date_filter += f"AND flight_date <= '{end_date}'"

    sql = f"""
        SELECT
            airport_iata,
            airport_name,
            SUM(total_arrivals)             AS total_arrivals,
            SUM(unique_airlines)            AS unique_airlines,
            SUM(unique_origins)             AS unique_origins
        FROM atlasiq_dev.mart_international_arrivals_by_airport
        WHERE 1=1
          {date_filter}
        GROUP BY airport_iata, airport_name
        ORDER BY total_arrivals DESC
    """
    return query(sql)