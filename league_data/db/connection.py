import os
import pyodbc


def get_connection() -> pyodbc.Connection:
    connection_string = (
        f"DRIVER={{{os.environ['DB_DRIVER']}}};"
        f"SERVER={os.environ['SERVER_NAME']};"
        f"DATABASE={os.environ['DataLake_NAME']};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )
    return pyodbc.connect(connection_string)


def close_connection(connection: pyodbc.Connection) -> None:
    connection.close()
