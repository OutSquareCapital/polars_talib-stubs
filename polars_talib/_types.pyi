import datetime as dt
from decimal import Decimal
from typing import Any

import polars as pl

type IntoExpr = (
    int
    | float
    | Decimal
    | dt.date
    | dt.time
    | dt.datetime
    | dt.timedelta
    | str
    | bool
    | bytes
    | list[Any]
    | pl.Expr
    | pl.Series
    | None
)
