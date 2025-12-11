import sqlite3
import pandas as pd
from pathlib import Path

# Directory configuration
WORKSPACE_PATH = Path(r"C:\Users\mhd81\OneDrive\Documents\CS1510_CW-2")
DB_FILE = WORKSPACE_PATH / "platform.db"


class DataRetriever:
    """Handles data retrieval operations from the database"""

    def __init__(self, database_path: Path = DB_FILE):
        self.db_path = database_path
        self.connection = self._establish_connection()

    def _establish_connection(self):
        """Create and return database connection"""
        return sqlite3.connect(self.db_path)

    def fetch_cyber_data(self) -> pd.DataFrame:
        """Retrieve all cybersecurity incident records"""
        query = "SELECT * FROM cyber_incidents"
        return pd.read_sql_query(query, self.connection)

    def fetch_dataset_info(self) -> pd.DataFrame:
        """Retrieve all dataset metadata records"""
        query = "SELECT * FROM datasets_metadata"
        return pd.read_sql_query(query, self.connection)

    def fetch_ticket_data(self) -> pd.DataFrame:
        """Retrieve all IT ticket records"""
        query = "SELECT * FROM it_tickets"
        return pd.read_sql_query(query, self.connection)

    def terminate_connection(self):
        """Close the database connection"""
        if self.connection:
            self.connection.close()

    def __enter__(self):
        """Context manager entry"""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit with automatic cleanup"""
        self.terminate_connection()


# Helper function for quick database queries
def query_table(table_name: str) -> pd.DataFrame:
    """Convenience function to query any table"""
    with DataRetriever() as retriever:
        query = f"SELECT * FROM {table_name}"
        return pd.read_sql_query(query, retriever.connection)