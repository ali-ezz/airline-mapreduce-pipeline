# Advanced Enterprise Airline & Attendance Big Data Pipeline

A production-grade end-to-end pipeline for synthetic airline and employee attendance analytics using Hadoop MapReduce, Docker, and automated validation.

## Overview

This repository delivers a complete Big Data engineering showcase that generates synthetic data, organizes it into a data hub, executes distributed Hadoop MapReduce jobs, validates output, and persists results to SQLite. It is designed for enterprise-style workflows with scalable dataset generation, custom Hadoop partitioning, and deterministic validation.

## Features

- Synthetic data generation for flights, cache logs, attendance, and master data
- Hadoop MapReduce implementation with map-side join and custom partitioner
- Docker-based Hadoop environment for repeatable execution
- Automated validation against expected outputs
- SQLite database population and data quality reporting
- Structured Data Hub organization and enterprise master dataset creation

## Tech Stack

- Python 3.12+ for orchestration, data generation, and validation
- Java 8+ with Hadoop MapReduce for distributed processing
- Docker for containerized Hadoop execution
- SQLite for local relational persistence
- pandas and numpy for CSV processing and dataset creation

## Installation

1. Clone the repository:
    ```bash
    git clone https://github.com/ali-ezz/-engineer-a-production-grade-end-to-end-Big-Data-pipeline-that-demonstrates-advanced-proficiency-.git
    cd -engineer-a-production-grade-end-to-end-Big-Data-pipeline-that-demonstrates-advanced-proficiency-
    ```
2. Create and activate a Python virtual environment:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```
3. Install Python dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4. Configure environment variables by copying `.env.example` and updating values as needed.

## Usage

### Prepare environment

Set required environment variables in your shell or load them from `.env.example`:

```bash
export JAVA_HOME=/Library/Java/JavaVirtualMachines/jdk-11.jdk/Contents/Home
export HADOOP_HOME=/usr/local/hadoop
export PROJECT_ROOT="$PWD"
```

### Generate datasets

```bash
python scripts/generate_datasets.py
```

### Build the database

```bash
python data_master/build_database.py
```

### Organize the Data Hub

```bash
python scripts/organize_data_hub.py
python scripts/build_enterprise_masters.py
```

### Run the full pipeline

```bash
bash run_full_app.sh
```

### Validate Hadoop output

```bash
python scripts/verify_datasets.py
```

## Project Structure

- `config/` - Hadoop job configuration and properties
- `data/` - input and cache staging paths for Hadoop execution
- `data_master/` - database build scripts
- `data_hub/` - generated CSV data, manifests, and database output
- `final_database/` - final persisted database artifacts
- `hadoop-tasks/` - Hadoop MapReduce source, Docker container, and task scripts
- `scripts/` - generation, orchestration, and validation scripts
- `tests/` - basic repository integrity tests

## Environment Variables

See `.env.example` for required variables. Key paths include:

- `JAVA_HOME` — Java Development Kit root
- `HADOOP_HOME` — Hadoop installation root
- `PROJECT_ROOT` — project root directory for relative path resolution

## Results

The project produces:

- validated Hadoop MapReduce outputs
- `data_quality_report.json`
- SQLite databases in `data_hub/database/` and `final_database/database/`
- deterministic validation reports for Task 2 and Task 18

## Roadmap

- Add automated integration tests for the pipeline
- Harden Docker Hadoop build and runtime compatibility
- Introduce metrics collection for execution time and data throughput
- Add optional deployment scripts for cloud-based Hadoop clusters

## Credits

- Repository author: ali-ezz
- Project concept: end-to-end Big Data pipeline covering Hadoop map-side join and custom partitioner patterns

## License

This project is licensed under the MIT License. See `LICENSE` for details.
