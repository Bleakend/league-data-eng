from datetime import datetime, timezone
import pyodbc

from league_data.models.champion import Champion


def insert_raw_champions(connection: pyodbc.Connection, data: list[Champion], version: str) -> int:
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    rows = [tuple(vars(item).values()) + (now,) for item in data]
    placeholders = ", ".join("?" for _ in rows[0])
    delete_sql_query = (
        f"DELETE FROM [static_entities].[raw_champion] "
        f"WHERE version = '{version}'"
    )
    sql_query = (
        f"INSERT INTO [static_entities].[raw_champion] "
        f"VALUES ({placeholders})"
    )

    cursor = connection.cursor()
    cursor.execute(delete_sql_query)
    cursor.fast_executemany = True
    cursor.executemany(sql_query, rows)
    connection.commit()
    return len(rows)
