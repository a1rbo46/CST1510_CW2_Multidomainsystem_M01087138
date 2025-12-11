import sqlite3
import pandas as pd
from pathlib import Path

# Configuration
ROOT_DIRECTORY = Path(r"C:\Users\mhd81\OneDrive\Documents\CS1510_CW-2")
DATABASE_FILE = ROOT_DIRECTORY / "platform.db"

# CSV file locations
CSV_FILES = {
    'cyber': ROOT_DIRECTORY / "cyber_incidents.csv",
    'datasets': ROOT_DIRECTORY / "datasets_metadata.csv",
    'tickets': ROOT_DIRECTORY / "it_tickets.csv"
}


class DataLoader:
    """Handles database operations and CSV imports"""

    def __init__(self, database_path: Path = DATABASE_FILE):
        self.db_path = database_path
        self.connection = None
        self.cur = None

    def connect(self):
        """Establish database connection"""
        self.connection = sqlite3.connect(self.db_path)
        self.cur = self.connection.cursor()

    def initialize_schema(self):
        """Create all required database tables"""

        # User accounts table
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL
            )
        """)

        # Cybersecurity incidents table
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS cyber_incidents (
                incidentid INTEGER PRIMARY KEY,
                timestamp TEXT,
                severity TEXT,
                category TEXT,
                status TEXT,
                description TEXT
            )
        """)

        # Dataset metadata table
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS datasets_metadata (
                datasetid INTEGER PRIMARY KEY,
                name TEXT,
                rows INTEGER,
                columns INTEGER,
                uploadedby TEXT,
                uploaddate TEXT
            )
        """)

        # IT support tickets table
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS it_tickets (
                ticketid INTEGER PRIMARY KEY,
                priority TEXT,
                description TEXT,
                status TEXT,
                assignedto TEXT,
                createdat TEXT,
                resolutiontimehours REAL
            )
        """)

        self.connection.commit()

    def import_csv_data(self, csv_file: Path, table_name: str):
        """Import data from CSV into specified table"""
        if not csv_file.exists():
            print(f"WARNING: {csv_file} not found. Skipping...")
            return

        print(f"Importing {table_name} from: {csv_file}")
        data_frame = pd.read_csv(csv_file)
        data_frame.to_sql(table_name, self.connection, if_exists="replace", index=False)
        print(f"Successfully imported {len(data_frame)} records into {table_name}")

    def populate_all_tables(self):
        """Load all CSV files into their respective tables"""
        self.import_csv_data(CSV_FILES['cyber'], 'cyber_incidents')
        self.import_csv_data(CSV_FILES['datasets'], 'datasets_metadata')
        self.import_csv_data(CSV_FILES['tickets'], 'it_tickets')

    def disconnect(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()


def main():
    """Main execution function"""
    print(f"Working directory: {ROOT_DIRECTORY}")
    print(f"Database location: {DATABASE_FILE}")

    loader = DataLoader()
    loader.connect()
    loader.initialize_schema()
    loader.populate_all_tables()
    loader.disconnect()

    print("\nDatabase setup complete - all tables created and populated.")


if __name__ == "__main__":
    main()