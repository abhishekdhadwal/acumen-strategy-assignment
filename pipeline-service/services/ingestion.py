import dlt
import requests
import os
from sqlalchemy.orm import Session
from models.customer import Customer

FLASK_API_URL = os.getenv("FLASK_API_URL", "http://mock-server:5000/api/customers")
DATABASE_URL = os.getenv("DATABASE_URL")

@dlt.resource(name="customers", write_disposition="merge", primary_key="customer_id")
def flask_customers_resource():
    """A dlt resource that fetches customers from the Flask API with pagination."""
    page = 1
    limit = 10
    while True:
        response = requests.get(f"{FLASK_API_URL}?page={page}&limit={limit}")
        response.raise_for_status()
        result = response.json()
        data = result.get("data", [])
        
        if not data:
            break
            
        yield data
        
        if len(data) < limit:
            break
        page += 1

def run_ingestion():
    """Runs the dlt pipeline with a fresh state."""
    # Using a new pipeline name to avoid any cached state issues
    pipeline = dlt.pipeline(
        pipeline_name="customer_ingestion_v2",
        destination="postgres",
        dataset_name="public",
    )
    
    # We run the pipeline. dlt will now create the table from scratch
    load_info = pipeline.run(flask_customers_resource())
    return load_info
