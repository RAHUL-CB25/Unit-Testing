# Unit Testing

## Overview

This project uses a small mock IPL dataset to practice data processing and unit testing. It reads CSV files, transforms the data into Python dictionaries, and validates the logic using Python's **unittest** framework and **coverage.py**.

## Clone the Repository

```bash
git clone <your-gitlab-repository-url>
cd unit-testing
```

---

## Project Structure

```text
unit-testing/
│
├── data/
│   ├── mock_matches.csv
│   └── mock_deliveries.csv
│
├── solutions/
│   ├── __init__.py
│   ├── problem1.py
│   ├── problem2.py
│   ├── problem3.py
│   └── problem4.py
│
├── tests/
│   ├── __init__.py
│   ├── test_problem1.py
│   ├── test_problem2.py
│   ├── test_problem3.py
│   └── test_problem4.py
│
├── requirements.txt
└── README.md
```

---

## Prerequisites

Verify that Python is installed:

```bash
python --version
```

If your system uses `python3`, replace `python` with `python3` in the commands below.

Install the project dependencies:

```bash
pip install -r requirements.txt
```

---

## Technologies

- Python
- CSV Module
- unittest
- coverage.py

---

## Running the Solutions

Run any problem using:

```bash
python solutions/problem1.py
```

Replace `problem1.py` with the required problem file.

---

## Running Unit Tests

Run a specific test file:

```bash
python -m unittest tests.test_problem1
```

Run all test cases:

```bash
python -m unittest discover -s tests
```

---

## Checking Test Coverage

Generate a coverage report:

```bash
coverage run -m unittest discover -s tests
```

Display the coverage summary:

```bash
coverage report
```

Generate an HTML coverage report:

```bash
coverage html
```

Open the generated report:

```text
htmlcov/index.html
```

---

## Notes

- A mock IPL dataset is used for testing instead of the original dataset.
- Unit tests validate the output returned by the `execute()` functions.
- Graph plotting is not included in the unit tests.
- Expected results are verified against the mock dataset.