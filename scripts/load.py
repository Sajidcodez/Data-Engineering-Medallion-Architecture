import sqlite3

def load_to_sqlite(data_frame, database_path, table_name):
    """
    Loads a pandas DataFrame into a SQLite database table.
    """
    connection = sqlite3.connect(database_path)
    data_frame.to_sql(table_name, connection, if_exists="replace", index=False)
    connection.close()
