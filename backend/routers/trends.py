from fastapi import APIRouter, Query
from typing import Optional
from athena import query

router = APIRouter(prefix="/trends", tags=["trends"])


@router.get("/by-keyword")
def get_trends_by_keyword(
    group: Optional[str] = Query(None, description="Keyword group filter")
):
    group_filter = ""
    if group:
        group_filter = f"AND grp = '{group}'"

    sql = f"""
        SELECT
            date,
            keyword,
            keyword_group,
            score,
            score_4w_avg,
            score_change
        FROM atlasiq_dev.mart_trends_by_keyword
        WHERE 1=1
          {group_filter}
        ORDER BY keyword, date
    """
    return query(sql)


@router.get("/groups")
def get_trend_groups():
    sql = """
        SELECT DISTINCT keyword_group
        FROM atlasiq_dev.mart_trends_by_keyword
        ORDER BY keyword_group
    """
    return query(sql)