from fastapi import APIRouter
from athena import query

router = APIRouter(prefix="/arrivals", tags=["arrivals"])


@router.get("/by-year")
def get_arrivals_by_year():
    sql = """
        SELECT
            year,
            arrivals,
            arrivals_change,
            growth_pct
        FROM atlasiq_dev.mart_arrivals_by_year
        ORDER BY year
    """
    return query(sql)