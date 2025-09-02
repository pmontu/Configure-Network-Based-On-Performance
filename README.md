# Network Performance Analysis

This project provides a Python script and supporting files for analyzing network performance metrics such as latency, bandwidth, and packet loss. It includes:
- A script to create and populate a SQLite database with mock data
- CSV headers for data export
- Instructions for extending the analysis

## Getting Started
1. Ensure you have Python 3 installed.
2. Run `setup_mock_db.py` to create and populate the database.
3. Use the provided CSV header for exporting or importing data.

## Files
- `setup_mock_db.py`: Script to create and populate the SQLite database
- `network_performance.csv`: Example CSV header

## Extending
You can add more metrics or analysis scripts as needed.

## Questions

- What is the average latency recorded in the network_performance table?
- Show all records where packet loss is greater than 0.2 percent.
- What was the maximum bandwidth observed on September 2, 2025?
- List the timestamps and latency values where latency exceeded 22 ms.
- How many entries have both bandwidth above 100 Mbps and packet loss below 0.1 percent?