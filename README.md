# Big Data Analytics Project

A reproducible Big Data Analytics project built using Python, Apache Spark, and other data processing tools.

This repository contains the project source code, environment configuration, and dependencies required to run the project consistently across different machines.

## 1. Prerequisites

Before getting started, make sure you have the following installed:

| Requirement | Version |
|---|---|
| Python | 3.12 |
| Java JDK | 17 |
| Apache Spark (PySpark) | 4.0.1 |
| uv | Latest |
| Git | Latest |

**Note:** PySpark requires Java. Make sure Java 17 is installed and properly configured.

## 2. Clone the Repository

Clone the repository using SSH:

```bash
git clone git@github.com:loubid/Big_Data.git
```

Alternatively, use HTTPS:

```bash
git clone https://github.com/loubid/Big_Data.git
```

Navigate to the project directory:

```bash
cd Big_Data
```

## 3. Install uv

We use **uv** to manage Python dependencies and virtual environments.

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

## 4. Set Up the Python Environment

The project uses:

- `pyproject.toml` to define project dependencies.
- `uv.lock` to ensure consistent dependency versions.
- `.python-version` to specify the required Python version.

Install all dependencies:

```bash
uv sync --locked
```

This command automatically:

- Creates a virtual environment (`.venv`).
- Installs the required Python version if needed and available.
- Installs all project dependencies.
- Uses the exact versions recorded in `uv.lock`.

**Important:** Do not install dependencies manually using pip. Use `uv sync --locked` to maintain a consistent environment.

## 5. Verify the Installation

Check the Python version:

```bash
uv run python --version
```

Check the PySpark version:

```bash
uv run python -c "import pyspark; print(pyspark.__version__)"
```

Expected output:

```text
4.0.1
```

## 6. Test Apache Spark

Run the following command to verify that Spark is working correctly:

```bash
uv run python -c "from pyspark.sql import SparkSession; spark = SparkSession.builder.master('local[2]').appName('BigDataTest').getOrCreate(); print('Spark Version:', spark.version); spark.stop()"
```

Expected result:

```text
Spark Version: 4.0.1
```

## 7. Project Structure

```text
Big_Data/
│
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
├── README.md
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── src/
│
├── scripts/
│
└── outputs/
```

*Note: The directory structure will be expanded as the project develops.*

## 8. Working with Dependencies

To add a new dependency:

```bash
uv add package_name
```

To add a development dependency:

```bash
uv add --dev package_name
```

After adding dependencies, commit both files:

- `pyproject.toml`
- `uv.lock`

Other team members can then synchronize their environments using:

```bash
uv sync --locked
```

## 9. Git Workflow

Before starting work, get the latest changes:

```bash
git pull origin main
```

After making changes:

```bash
git add .
git commit -m "Describe your changes"
git push origin main
```

## 10. Important Notes

- Do not upload virtual environments (`.venv/`).
- Do not upload large datasets or temporary files unless explicitly required.
- Keep `uv.lock` updated and committed.
- Use Python 3.12 and Java 17 for the configured environment.
- Make sure to stop Spark sessions after completing your tasks using `spark.stop()`.

---

**Big Data Analytics Project**  
Developed as part of the Big Data Analytics course.# Big_Data
