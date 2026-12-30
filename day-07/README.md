# Day 07 — End-to-End Data Pipeline CLI

A modular, configurable, and testable Python data pipeline that automates dataset downloading, cleaning, exploratory analysis, visualization, and report generation.

## Overview

This project implements an end-to-end data processing pipeline using the Titanic dataset.

The pipeline automatically:

- Downloads a dataset from a configurable URL.
- Handles missing values and removes duplicate records.
- Performs exploratory data analysis.
- Generates visualizations using Matplotlib and Seaborn.
- Produces a structured summary report.
- Logs pipeline execution and errors.
- Runs automated tests using Pytest.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.15+ | Core programming language |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Requests | Dataset downloading |
| python-dotenv | Environment configuration |
| Logging | Execution and error tracking |
| Pytest | Automated testing |
| uv | Dependency and project management |
| GitHub Actions | Continuous Integration |

## Project Structure

```text
day-07/
├── src/
│   └── data_pipeline/
│       ├── __init__.py
│       ├── main.py
│       ├── config.py
│       ├── logger.py
│       ├── download.py
│       ├── clean.py
│       ├── analyze.py
│       └── report.py
│
├── tests/
│   ├── conftest.py
│   ├── test_clean.py
│   └── test_analyze.py
│
├── output/                 # Generated files (Git ignored)
├── .env                    # Local configuration (Git ignored)
├── .env.example            # Configuration template
├── .gitignore
├── pyproject.toml
└── README.md
```

## Pipeline Workflow

```text
       Dataset URL
            |
            v
    Download Dataset
            |
            v
      Clean Dataset
            |
            v
     Analyze Dataset
            |
       +----+----+
       |         |
       v         v
   Generate    Generate
    Charts      Report
       |         |
       +----+----+
            |
            v
     Pipeline Complete
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/jaylearnsflow/flow.git
cd flow/day-07
```

### 2. Install uv

If you don't already have uv installed, follow the official installation instructions:

https://docs.astral.sh/uv/getting-started/installation/

### 3. Install dependencies

```bash
uv sync
```

### 4. Configure environment variables

Create a `.env` file in the `day-07` directory using `.env.example` as a template.

```env
DATASET_URL=https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv
OUTPUT_DIR=output
```

## Running the Pipeline

Execute the complete pipeline:

```bash
uv run python -m data_pipeline.main
```

The pipeline downloads, cleans, analyzes, and generates the final report automatically.

## Output

The pipeline generates the following files inside the `output/` directory:

```text
output/
├── raw_data.csv
├── cleaned_data.csv
├── summary_report.txt
└── charts/
    ├── age_distribution.png
    ├── gender_survival.png
    └── class_survival.png
```

### Sample Analysis Results

| Metric | Result |
|---|---:|
| Total passengers | 891 |
| Survival rate | 38.38% |
| Average age | 29.36 years |
| Female survival rate | 74.20% |
| Male survival rate | 18.89% |

### Generated Visualizations

- Passenger age distribution.
- Survival rate by gender.
- Survival rate by passenger class.

## Running Tests

Run the automated test suite:

```bash
uv run python -m pytest -v
```

The tests cover:

- Duplicate removal and missing-value handling.
- Dataset analysis and calculation of key statistics.

**Test result:** 2 tests passed.

## Continuous Integration

GitHub Actions is configured to automatically run the test suite when changes are pushed or pull requests are opened for the `day-07` project.

The workflow:

1. Checks out the repository.
2. Installs uv.
3. Sets up Python.
4. Installs project dependencies.
5. Executes automated tests.

## Key Learnings

Through this project, I practised:

- Building modular Python applications.
- Structuring projects using the `src` layout.
- Managing dependencies and environments with uv.
- Working with environment variables.
- Implementing logging and exception handling.
- Automating data cleaning and analysis.
- Generating data visualizations and reports.
- Writing automated tests with Pytest.
- Configuring Continuous Integration with GitHub Actions.

---

**Part of my 90-Day AI Engineer Roadmap — Day 07 of 90.**