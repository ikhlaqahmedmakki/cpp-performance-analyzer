# cpp-performance-analyzer

## What it does
This project compares log processing speed between C++ and Python. It counts HTTP status codes from CSV log files of varying sizes.

## How it works
The C++ utility reads comma separated log records line by line using an optimized unordered map data structure. A Python benchmarking script runs the C++ executable alongside a pure Python baseline function across small, medium, and large log datasets. Matplotlib generates performance charts from the recorded timing results.

## Performance Results
On large datasets with one million rows, C++ completes processing in 0.70 seconds while Python takes 1.46 seconds. C++ provides superior throughput for large scale log parsing tasks.

## Tech Stack
- C++17
- Python 3
- Pandas
- Matplotlib

## How to Build and Run
1. Build the C++ binary using `build.bat` or the Makefile.
2. Generate synthetic log data by running `python scripts/generate_data.py`.
3. Execute benchmarks with `python scripts/benchmark.py`.
4. Generate visualizations with `python scripts/visualize.py`.

![Performance Comparison](images/performance_comparison.png)
