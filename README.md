# Dockerized Data Pipeline

This project implements a data pipeline that fetches customer data from a Flask mock server, ingests it into a PostgreSQL database via a FastAPI service, and provides endpoints to query the data using `dlt`.

## Project Structure

- `mock-server/`: Flask API serving customer data from a JSON file.
- `pipeline-service/`: FastAPI service that handles data ingestion using `dlt` and exposes a REST API for the database.
- `docker-compose.yml`: Orchestrates the PostgreSQL, Flask, and FastAPI containers.

## Getting Started

### Prerequisites

- Docker
- Docker Compose
- Python 3.10 (used inside containers)

### Running the Project

1. Start the containers:
   ```bash
   docker-compose up -d --build
   ```

2. Trigger the Data Ingestion:
   ```bash
   curl -X POST http://localhost:8000/api/ingest
   ```

3. Verify services are running:
   - **FastAPI Swagger Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
   - **Flask Mock Server**: [http://localhost:5001/api/health](http://localhost:5001/api/health)
   - **PostgreSQL**: `localhost:5433` (User: `postgres`, Pass: `password`)

## API Endpoints

### Pipeline Service (FastAPI - Port 8000)
- `POST /api/ingest`: Triggers the `dlt` ingestion process (fetches all pages from Flask, upserts to PostgreSQL).
- `GET /api/customers`: Paginated customers directly from PostgreSQL.
- `GET /api/customers/{id}`: Single customer detail from PostgreSQL.

### Mock Server (Flask - Port 5001)
- `GET /api/health`: Health status.
- `GET /api/customers`: Paginated customers from JSON.
- `GET /api/customers/{id}`: Single customer detail.

## Implementation Details

- **Ingestion**: Built using the **`dlt` (Data Load Tool)** library for robust, schema-aware data loading.
- **Upsert**: The pipeline uses a `merge` write disposition to ensure records are updated if they already exist.
- **Database**: PostgreSQL 15 with strict schema mapping using SQLAlchemy.
