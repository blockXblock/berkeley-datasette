from datasette.app import Datasette
import os

# Get database path
db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "berkeley_housing_map.db")
metadata_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "metadata.json")

# Create Datasette instance
ds = Datasette(
    [db_path],
    metadata=metadata_path,
    settings={
        "max_returned_rows": 1000,
        "sql_time_limit_ms": 3500,
    }
)

# Export for Vercel
app = ds.app()
