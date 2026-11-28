# Airline MapReduce Pipeline

Two Java Hadoop MapReduce jobs, one for airline route revenue and one for attendance by time slot, with Docker and shell scripts around them. **The pipeline is not runnable as committed:** the data generators and input files are missing.

Team project. This is a fork of [Ahmedbakr78's original repository](https://github.com/Ahmedbakr78/engineer-a-production-grade-end-to-end-Big-Data-pipeline-that-demonstrates-advanced-proficiency).

## How it works

```mermaid
flowchart LR
  G["Data generators<br/>(missing)"] -.-> F[flights_full.csv]
  G -.-> R[route cache CSV]
  G -.-> A[attendance_full.csv]
  R -- distributed cache --> M2
  F --> M2["Task 2 mapper<br/>join route, revenue = passengers x fare"]
  M2 --> R2["1 reducer<br/>revenue and passengers per route"]
  A --> M18["Task 18 mapper<br/>validate slot and presence"]
  M18 --> P["TimeSlotPartitioner"]
  P --> E0[Morning reducer]
  P --> E1[Afternoon reducer]
  P --> E2[Evening reducer]
```

## What is in the code

- **Task 2, route revenue join** (`hadoop-tasks/task2/`): the mapper loads a route file (`routeCode,origin,destination,distanceKm`) from the distributed cache and joins it with flight rows (`flightId,routeCode,passengerCount,fare`, integer values). The reducer writes total revenue and passengers per `origin-destination`. Unknown route codes are kept with an `UNKNOWN_` prefix. Malformed and non-positive rows are skipped and counted.
- **Task 18, time-slot partitioning** (`hadoop-tasks/task18/`): attendance rows (`employee_id,time_slot,present,department,date`, or rows with 8 or more columns) go through a custom partitioner to three reducers: Morning, Afternoon and Evening. Each reports present, absent, total, unique employees and attendance rate.
- A `Dockerfile` (Ubuntu 20.04, OpenJDK 8, Hadoop 3.3.1) and `scripts/run_all.sh`, which builds the image, compiles both jobs and runs them in a container.
- Python scripts that load CSV files into SQLite (`data_master/build_database.py`) and merge CSV files into master datasets (`hadoop-tasks/scripts/build_enterprise_masters.py`).

## What is missing

Neither this fork nor the original repository contains these:

| Missing | Needed by |
| --- | --- |
| `scripts/generate_datasets.py` | `generate_and_run_full.sh` (default mode) |
| `scripts/generate_project_bigdata.py` | `generate_and_run_full.sh` (`bigdata` mode) |
| `routes_full.csv`, `flights_full.csv`, `attendance_full.csv` | `run_all.sh` with `INPUT_PROFILE=generated` |
| `cache_*`, `flights_*`, `attendance_*` (`real` or `sample`) CSV files | `run_all.sh` with its other input profiles |

`generate_and_run_full.sh` also changes to the repository root and then calls scripts by `scripts/...` paths, while the scripts are in `hadoop-tasks/scripts/`.

## Running it

There is no working end-to-end command. The following is **untested**: with Docker running and Bash 4 or newer (the Bash shipped with macOS is older), you would supply your own three CSV files in the formats above as `data_hub/csv/routes_full.csv`, `flights_full.csv` and `attendance_full.csv`, then run:

```bash
mkdir -p outputs
cd hadoop-tasks
INPUT_PROFILE=generated bash scripts/run_all.sh
```

Python dependencies for the helper scripts:

```bash
git clone https://github.com/ali-ezz/airline-mapreduce-pipeline.git
cd airline-mapreduce-pipeline
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Saved reports

[`generation_summary.json`](data_master/generated_data/generation_summary.json) and [`data_quality_report.json`](data_master/generated_data/data_quality_report.json) were committed with the original code. They describe synthetic data (for example 500 routes and 50,000 flight rows). The data and its generator are not included, so these numbers cannot be reproduced.

## What was checked

- `python3 -m unittest discover -s tests` passes. The test **only checks that a few files exist**; it does not test the jobs or scripts.
- Not verified: Java compilation, the Hadoop jobs, the Docker image, the shell scripts, the Python helpers and installation of the pinned dependencies.

## Limitations

- No input data or generators, as listed above.
- `verify_datasets.py` only counts rows of two CSV files; its "PDF" report is plain text.
- `config/job.properties` is not read by the Java code or the scripts.

## Project structure

```text
config/        job settings (reference only)
data_master/   SQLite loader and saved JSON reports
hadoop-tasks/  Dockerfile, task2/ and task18/ Java jobs, scripts/
tests/         file-existence check
```

## Team

Team project. Members from the commit history:

- [Ahmedbakr78](https://github.com/Ahmedbakr78), who committed the pipeline code
- [ali-ezz](https://github.com/ali-ezz)

## License

[GNU AGPL-3.0](LICENSE), the license of the original repository.
