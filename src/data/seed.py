from pg8000.native import Connection, Error
from src.api.helpers import get_db_connection, DBConnectionException, logger
import json
import os
from typing import Any


def get_data(data_name: str, path: str = None) -> dict:
    if not path:
        path = os.path.dirname(os.path.realpath(__file__))
    with open(f"{path}/{data_name}.json", "r") as f:
        data = json.load(f)
    cols = list(data[data_name][0].keys())
    quoted = [quote_identifier(c) for c in cols]
    col_str = f'({", ".join(quoted)})'
    values = []
    quote_value = lambda x: f"'{x}'" if type(x) == str else str(x)
    for d in data[data_name]:
        value_list = [quote_value(v) for v in d.values()]
        value_str = f"({', '.join(value_list)})"
        values.append(value_str)
    return {"columns": col_str, "values": values}


def quote_identifier(item: Any) -> str:
    has_uppers = lambda x: x.lower() != x
    if type(item) == str and has_uppers(item):
        return f'"{item}"'
    return item


def construct_insert(table_name: str, path: str = None) -> str:
    parsed_data = get_data(table_name, path=path)
    value_inputs = ",\n".join(parsed_data["values"])
    command = (
        f"insert into identifier(:table) {parsed_data['columns']}"
        "\n"
        "values\n"
        f"{value_inputs};"
    )
    return command
