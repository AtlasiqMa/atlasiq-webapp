import os
import boto3
import pandas as pd
from pyathena import connect
from pyathena.pandas.cursor import PandasCursor


DATABASE    = "atlasiq_dev"
S3_STAGING  = "s3://atlasiq-data-lake/athena-results/"
REGION      = os.getenv("AWS_DEFAULT_REGION", "eu-west-2")


def get_connection():
    return connect(
        s3_staging_dir         = S3_STAGING,
        region_name            = REGION,
        aws_access_key_id      = os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key  = os.getenv("AWS_SECRET_ACCESS_KEY"),
        cursor_class           = PandasCursor,
    )


def query(sql: str) -> list:
    """
    Execute a SQL query against Athena.
    Returns a list of dicts — JSON serializable.
    """
    conn = get_connection()
    df   = conn.cursor().execute(sql).as_pandas()
    return df.to_dict(orient="records")