# Enterprise Airline Attendance Pipeline

A polished enterprise-grade data pipeline for synthetic airline and attendance analytics using Hadoop MapReduce, Docker, and SQLite validation.

## Overview

This repository demonstrates a full Big Data engineering workflow for enterprise analytics. It generates synthetic airline and attendance data, executes Hadoop MapReduce jobs in a Docker environment, validates outputs, and loads results into SQLite.

## Features

- Synthetic data generation for airline flights, attendance, and master datasets
- Hadoop MapReduce jobs with custom partitioning and join logic
- Docker-based Hadoop execution for reproducible runs
- Data validation reports and deterministic verification
- SQLite persistence for final datasets
- Clear structure for configuration, generated data, and automation scripts

## Tech Stack

- Python 3.12+ for orchestration, data generation, and validation
- Java 8+ with Hadoop MapReduce for distributed processing
- Docker for containerized Hadoop execution
- SQLite for local relational persistence
- pandas and numpy for data processing

## Installation

1. Clone the repository:
    ```bash
    git clone https://github.com/ali-ezz/enterprise-airline-attendance-big-data-pipeline.git
    cd enterprise-airline-attendance-big-data-pipeline
    ```
2. Create and activate a Python virtual environment:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```
3. Install the Python dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4. Copy the environment example and update the values for your setup:
    ```bash
    cp .env.example .env
    ```

## Environment Variables

Update `.env` with your local environment values. Required variables include:

- `PROJECT_ROOT` — the project root directory
- `JAVA_HOME` — Java Development Kit root
- `HADOOP_HOME` — Hadoop installation root
- `HADOOP_CLASSPATH` — Hadoop classpath for Java execution

## Usage

### Prepare the system environment

```bash
export JAVA_HOME=/Library/Java/JavaVirtualMachines/jdk-11.jdk/Contents/Home
export HADOOP_HOME=/usr/local/hadoop
export PROJECT_ROOT="$PWD"
```

### Run the full pipeline

Use the provided orchestration script for an end-to-end run:

```bash
bash hadoop-tasks/scripts/generate_and_run_full.sh
```

### Build the SQLite database

```bash
python data_master/build_database.py
```

### Organize generated data and enterprise masters

```bash
python hadoop-tasks/scripts/organize_data_hub.py
python hadoop-tasks/scripts/build_enterprise_masters.py
```

### Validate outputs

```bash
python hadoop-tasks/scripts/verify_datasets.py
```

## Project Structure

- `config/` — Hadoop job configuration and properties
- `data/` — input and cache staging for Hadoop execution
- `data_master/` — database build and validation scripts
- `data_hub/` — generated CSV data and intermediate results
- `final_database/` — final persisted SQLite artifacts
- `hadoop-tasks/` — Hadoop MapReduce source, Docker container setup, and task automation
- `.github/` — issue and pull request templates
- `tests/` — repository-level tests

## Results

The project produces:

- validated Hadoop MapReduce output data
- `data_quality_report.json` and deterministic validation reports
- SQLite databases in `final_database/database/`
- a structured enterprise data hub for downstream analytics

## Future Improvements

- Add automated integration and regression tests
- Harden Docker/Hadoop compatibility across macOS and Linux
- Add performance metrics tracking and throughput reporting
- Support optional cloud deployment for scalable Hadoop clusters

## License

This project is licensed under the MIT License. See `LICENSE` for details.
