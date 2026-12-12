# Global E-Commerce Big Data Analytics

## 1. Project Overview

This project focuses on analyzing a global e-commerce dataset containing **more than 1 million transaction records and 62 columns**, covering the period from 2024 to 2026.

The project applies Big Data technologies to explore, clean, and process large-scale transaction data. It also calculates revenue by product category and compares the performance of different data processing approaches.

**Dataset:** Global E-Commerce Dataset (1M+ Records, 2024–2026)  
**Source:** Kaggle  
**Dataset Link:** [Global E-Commerce Dataset](https://www.kaggle.com/datasets/akrambelha/global-e-commerce-dataset-1m-records-20242026)  
**Original File:** `ecommerce_dataset_+1m.csv`

The dataset is not included in this repository because of its large size. It must be downloaded separately from Kaggle.

## 2. Technologies and Versions

The project was developed and tested using the following technologies:

| Technology | Version |
|---|---|
| Python | 3.12.3 |
| Java JDK | 17 |
| Apache Hadoop | 3.5.0 |
| HDFS | Hadoop 3.5.0 |
| YARN | Hadoop 3.5.0 |
| Hadoop MapReduce | Hadoop 3.5.0 |
| Apache Spark | 4.0.1 |
| PySpark | 4.0.1 |
| uv | 0.13.13 |

**Spark Execution Mode:** `local[*]`

## 3. Prerequisites

Before getting started, make sure you have the following installed:

- Linux environment (tested on Linux Mint).
- Python 3.12.
- Java JDK 17.
- Apache Hadoop 3.5.0.
- Apache Spark / PySpark 4.0.1.
- uv package manager.
- Git.

Java must be properly installed and configured for Hadoop and Spark to work.

## 4. Clone the Repository

Clone the repository using HTTPS:

```bash
git clone https://github.com/loubid/Big_Data.git
```

Navigate to the project directory:

```bash
cd Big_Data
```

## 5. Python Environment Setup

The project uses **uv** to manage Python dependencies and virtual environments.

### 5.1 Install uv

On Linux / macOS:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

On Windows (PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify the installation:

```bash
uv --version
```

### 5.2 Install Project Dependencies

The project uses:

- `pyproject.toml` to define project dependencies.
- `uv.lock` to ensure consistent dependency versions.
- `.python-version` to specify the Python version.

Install the dependencies:

```bash
uv sync --locked
```

This command creates the virtual environment and installs the required dependencies.

**Important:** Use `uv sync --locked` instead of manually installing project dependencies with pip.

### 5.3 Verify the Environment

Check the Python version:

```bash
uv run python --version
```

Check the PySpark version:

```bash
uv run python -c "import pyspark; print(pyspark.__version__)"
```

Expected PySpark version:

```text
4.0.1
```

## 6. Hadoop Configuration

The project uses Apache Hadoop 3.5.0 in a single-node environment with HDFS and YARN.

The configuration includes:

- **HDFS:** Local NameNode and DataNode storage with replication factor set to 1.
- **MapReduce:** Configured to run on YARN.
- **YARN:** Resource allocation configured for a single-node environment.
- **Hadoop Streaming:** Used to execute Python Mapper, Combiner, and Reducer scripts.

The main Hadoop configuration files are:

- `core-site.xml`
- `hdfs-site.xml`
- `mapred-site.xml`
- `yarn-site.xml`

These files are located in:

```text
$HADOOP_HOME/etc/hadoop/
```

Before running the project, configure Hadoop's environment variables and update local storage paths in `hdfs-site.xml` and Hadoop installation paths where required.

The resource allocation settings may need adjustment depending on the available system memory.

### 6.1 Start Hadoop Services

Start HDFS:

```bash
start-dfs.sh
```

Start YARN:

```bash
start-yarn.sh
```

Verify the running services:

```bash
jps
```

Check YARN nodes:

```bash
yarn node -list
```

To stop the services:

```bash
stop-yarn.sh
stop-dfs.sh
```

**Note:** The NameNode should only be formatted when initializing a new HDFS environment for the first time.

## 7. Dataset Setup in HDFS

Download the dataset from Kaggle and place the original CSV file inside:

```text
data/raw/
```

Create the required HDFS directories:

```bash
hdfs dfs -mkdir -p /ecommerce_project/raw
hdfs dfs -mkdir -p /ecommerce_project/processed
```

Upload the raw dataset:

```bash
hdfs dfs -put data/raw/ecommerce_dataset_+1m.csv /ecommerce_project/raw/
```

Verify the uploaded file:

```bash
hdfs dfs -ls -h /ecommerce_project/raw/
```

The project uses the following HDFS locations:

| Purpose | HDFS Path |
|---|---|
| Raw Dataset | `/ecommerce_project/raw/ecommerce_dataset_+1m.csv` |
| Cleaned Dataset | `/ecommerce_project/processed/ecommerce_cleaned` |
| MapReduce Output | `/ecommerce_project/output/` |

## 8. Hadoop MapReduce Implementation

The project implements revenue aggregation using Hadoop Streaming.

The implementation consists of three Python scripts:

| Component | File | Responsibility |
|---|---|---|
| Mapper | `src/mapreduce/mapper.py` | Extracts category and revenue from each record. |
| Combiner | `src/mapreduce/combiner.py` | Performs local aggregation before sending data to the reducer. |
| Reducer | `src/mapreduce/reducer.py` | Calculates the final revenue for each category. |

Hadoop Streaming allows Python scripts to run as Mapper, Combiner, and Reducer tasks.

YARN manages the execution of the MapReduce job.

## 9. PySpark Implementation

The project uses PySpark for distributed data processing through two approaches:

### 9.1 RDD

Uses Resilient Distributed Datasets (RDDs), transformations, and actions to calculate revenue by category.

### 9.2 DataFrame

Uses Spark DataFrames and built-in functions to perform data aggregation and analysis.

The Spark session uses the following configuration:

```python
from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("ECommerceBigData")
    .master("local[*]")
    .getOrCreate()
)
```

The datasets are accessed from HDFS using their configured HDFS paths.

## 10. Running the Project

Start JupyterLab:

```bash
uv run jupyter lab
```

Run the notebooks in the following order:

| Notebook | Phase | Description |
|---|---|---|
| `01_dataset_exploration.ipynb` | Phase 1 | Dataset exploration and initial analysis. |
| `02_pyspark_implementation.ipynb` | Phase 2 | Data processing and revenue aggregation using PySpark RDD and DataFrame. |
| `03_performance_comparison.ipynb` | Phase 3 | Performance comparison between different processing approaches. |

The MapReduce scripts are located in:

```text
src/mapreduce/
```

Make sure HDFS and YARN are running before executing the relevant processing tasks.

## 11. Performance Comparison

The project compares four approaches for revenue aggregation:

1. Pandas.
2. Hadoop MapReduce.
3. PySpark RDD.
4. PySpark DataFrame.

Execution time is measured to evaluate the performance of each approach on the project dataset.

## 12. Project Structure

```text
Big_Data/
│
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
├── README.md
├── DATASET.txt
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_dataset_exploration.ipynb
│   ├── 02_pyspark_implementation.ipynb
│   └── 03_performance_comparison.ipynb
│
├── src/
│   └── mapreduce/
│       ├── mapper.py
│       ├── combiner.py
│       └── reducer.py
│
└── reports/
```

**Note:** The `data/` directory is excluded from Git because the dataset and processed files are large.

## 13. Working with Dependencies

To add a new dependency:

```bash
uv add package_name
```

To add a development dependency:

```bash
uv add --dev package_name
```

After modifying dependencies, commit both:

- `pyproject.toml`
- `uv.lock`

Other team members can synchronize their environments using:

```bash
uv sync --locked
```

## 14. Important Notes

- Download the dataset separately from Kaggle.
- Configure Hadoop paths according to your installation.
- Start HDFS and YARN before running tasks that depend on them.
- Run the notebooks in the specified order.
- The project was tested using a single-node Hadoop environment.
- Do not upload virtual environments, large datasets, or temporary files to Git.
- Use `uv sync --locked` to maintain consistent Python dependencies.

---

**Big Data Analytics Project**  
Developed as part of the Big Data Analytics course.
