# E-commerce Data Engineering Pipeline

End-to-end ETL project for e-commerce datasets using AWS S3, Pandas, and Prefect orchestration.

Proyecto ETL end-to-end para datos de e-commerce usando AWS S3, Pandas y orquestacion con Prefect.

## Overview | Resumen

This repository implements a practical data pipeline that:
- Uploads raw CSV files to a data lake in S3
- Cleans and transforms domain datasets (customers, products, orders, order items, reviews)
- Generates business metrics (customer, product, monthly sales)
- Orchestrates execution with Prefect tasks and flow retries

Este repositorio implementa un pipeline de datos que:
- Carga archivos CSV raw a un data lake en S3
- Limpia y transforma datasets de negocio (customers, products, orders, order items, reviews)
- Genera metricas de negocio (cliente, producto, ventas mensuales)
- Orquesta la ejecucion con tareas de Prefect y reintentos

## Tech Stack

- Python 3.12
- Prefect 3
- Pandas
- AWS S3 (boto3)
- Docker + Docker Compose

## Project Structure | Estructura

```text
.
├─ data/
│  ├─ raw/                          # Input CSV files
│  └─ *.json / *.parquet            # Samples and outputs
├─ data-pipeline/
│  ├─ config/
│  │  ├─ aws_config.yaml
│  │  └─ prefect_config.yaml
│  ├─ infrastructure/docker/
│  │  └─ Dockerfile
│  ├─ src/
│  │  ├─ data-ingestion/s3_uploader_raw.py
│  │  ├─ data-processing/data_processing_raw.py
│  │  └─ orchestration/prefect_flows_raw.py
│  └─ tests/
│     └─ test_aws_connection.py
└─ prefect.yaml
```

## Prerequisites | Requisitos

- Python 3.10+
- Docker Desktop (optional but recommended)
- AWS account with S3 permissions

Create a root `.env` file in the project folder:

Crea un archivo `.env` en la raiz del proyecto:

```env
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_DEFAULT_REGION=us-east-1
AWS_S3_BUCKET_NAME=ecommercedatalakev1
```

## Quick Start (Local)

```bash
pip install -r data-pipeline/requirements.txt
python data-pipeline/tests/test_aws_connection.py
python data-pipeline/src/data-ingestion/s3_uploader_raw.py
python data-pipeline/src/orchestration/prefect_flows_raw.py
```

Expected result:
- Raw files uploaded under `raw-data/`
- Processed datasets uploaded under `processed/`
- Metrics uploaded under `processed/metrics/`

Resultado esperado:
- Archivos raw cargados en `raw-data/`
- Datasets procesados cargados en `processed/`
- Metricas cargadas en `processed/metrics/`

## Quick Start (Docker + Prefect UI)

```bash
cd data-pipeline
docker compose up -d
```

Open Prefect UI:
- http://localhost:4200

Run scripts inside the container:

Ejecutar scripts dentro del contenedor:

```bash
docker compose exec data-pipeline python data-pipeline/src/data-ingestion/s3_uploader_raw.py
docker compose exec data-pipeline python data-pipeline/src/orchestration/prefect_flows_raw.py
```

## ETL Flow | Flujo ETL

1. Ingestion | Ingesta:
   - `data/raw/*.csv` -> S3 `raw-data/`
2. Processing | Procesamiento:
   - Download from S3, clean/normalize, enrich datasets
3. Metrics | Metricas:
   - Customer metrics, product metrics, monthly sales
4. Load | Carga:
   - Upload processed data to S3 `processed/` and `processed/metrics/`

## Prefect Deployment

Deployment metadata is defined in `prefect.yaml`:
- Flow name: `ecommerce_etl_pipeline`
- Entrypoint: `data-pipeline/src/orchestration/prefect_flows_raw.py:process_ecommerce_data`
- Schedule: interval every 120 seconds

Los metadatos de deployment estan en `prefect.yaml`:
- Nombre del flow: `ecommerce_etl_pipeline`
- Entrypoint: `data-pipeline/src/orchestration/prefect_flows_raw.py:process_ecommerce_data`
- Programacion: intervalo cada 120 segundos

## Configuration Files | Configuracion

- `data-pipeline/config/aws_config.yaml`: S3 structure, retention, security
- `data-pipeline/config/prefect_config.yaml`: retries, task timeout, server API URL

## Troubleshooting

- AWS connection fails:
  - Verify `.env` values and IAM permissions
  - Run `python data-pipeline/tests/test_aws_connection.py`

- Prefect UI unavailable:
  - Ensure Docker is running
  - Restart services with `docker compose restart` from `data-pipeline/`

- No output files in S3:
  - Confirm raw files exist in `data/raw/`
  - Check bucket name in `.env` and `aws_config.yaml`

## Known Notes | Notas conocidas

- `docker-compose.yml` starts the `data-pipeline` service with `tail -f /dev/null` by default; run scripts explicitly via `docker compose exec`.
- `data-pipeline/infrastructure/docker/Dockerfile` default CMD references `src/orchestration/prefect_flows.py`; current flow file in this repo is `src/orchestration/prefect_flows_raw.py`.

## Next Improvements | Mejoras siguientes

- Add CI checks for tests and linting
- Add data quality validation rules
- Add `.env.example` for faster onboarding

## Author

David Rivas