# Batch-Nov-2026-14

# Machine Monitoring System

## 1. Project Overview

The Machine Monitoring System is a Python-based CLI application designed to monitor machine production data and calculate Overall Equipment Effectiveness (OEE).

It processes simulated machine data stored in CSV files and generates reports for production, machine stops, data gaps and OEE.

## 2. Features

- **Stop Detection:** Detects machine stops and classifies them as minor or major.
- **Production Calculation:** Calculates total production using cumulative part counts and handles counter resets.
- **Data Gap Detection:** Identifies missing machine data and generates alerts for long gaps.
- **OEE Calculation:** Calculates Availability, Performance, Quality and Overall Equipment Effectiveness.
- **Exception Handling:** Handles missing files and invalid CSV values.
- **CLI Interface:** Provides a menu-driven interface to access different functionalities.

## 3. Project Structure

```text
UST_Global/
│
├── main.py
├── src/
│   ├── __init__.py
│   ├── stop_detector.py
│   ├── gap_detection.py
│   ├── production_calculate.py
│   ├── data_collection.py
│   ├── oee_calculator.py
│   └── models.py
│
├── data/
│   └── Machine_Data.csv
│
├── test/
│   ├── test_production.py
│   ├── test_stop_detector.py
│   ├── test_gap_detection.py
│   ├── test_oee.py
│   └── test_data_collection.py
│
├── requirement.txt
├── .gitignore
└── README.md
```

## 4. Technologies Used

- Python
- CSV
- Pytest
- Mypy
- Git


## 5. Running Tests

Run all test cases:

```bash
python -m pytest -v
```

Run a specific test file:

```bash
python -m pytest test/test_production.py -v
```

## 6. Static Type Checking

Run mypy to check type-related issues:

```bash
python -m mypy src/
```

## 7. Input Data Format

The application uses CSV files containing machine production data.

Example:

```csv
machine_id,timestamp,machine_state,part_count
M001,2026-12-02 06:00:00,RUN,1
M001,2026-12-02 06:00:01,RUN,2
M001,2026-12-02 06:00:02,STOP,2
```

## 8. OEE Metrics

- **Availability:** Run Time / Planned Production Time
- **Performance:** (Ideal Cycle Time × Total Production) / Run Time
- **Quality:** Good Production / Total Production
- **OEE:** Availability × Performance × Quality
