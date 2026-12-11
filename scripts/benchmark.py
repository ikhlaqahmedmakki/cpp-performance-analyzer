import os
import subprocess
import time
from collections import defaultdict
import pandas as pd

def pure_python_analyze(filepath):
    counts = defaultdict(int)
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) >= 5:
                status = parts[4]
                counts[status] += 1
    return counts

def main():
    files = [
        ('small', '08_cpp-performance-analyzer/data/small.csv'),
        ('medium', '08_cpp-performance-analyzer/data/medium.csv'),
        ('large', '08_cpp-performance-analyzer/data/large.csv')
    ]
    
    os.makedirs('08_cpp-performance-analyzer/reports', exist_ok=True)
    results = []

    analyzer_exe = os.path.abspath('08_cpp-performance-analyzer/bin/analyzer.exe')

    for name, path in files:
        if not os.path.exists(path):
            print(f"File not found: {path}")
            continue
        
        file_size_mb = os.path.getsize(path) / (1024 * 1024)
        num_rows = sum(1 for _ in open(path, 'r', encoding='utf-8'))

        # Benchmark C++
        start = time.perf_counter()
        subprocess.run([analyzer_exe, path], stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        cpp_time = time.perf_counter() - start

        # Benchmark Python
        start = time.perf_counter()
        pure_python_analyze(path)
        py_time = time.perf_counter() - start

        print(f"[{name.upper()}] Rows: {num_rows} | C++: {cpp_time:.4f}s | Python: {py_time:.4f}s")
        results.append({
            'File': name,
            'Rows': num_rows,
            'SizeMB': file_size_mb,
            'CppTimeSec': cpp_time,
            'PythonTimeSec': py_time
        })

    df = pd.DataFrame(results)
    df.to_csv('08_cpp-performance-analyzer/reports/performance_results.csv', index=False)
    print("Benchmarking results saved to reports/performance_results.csv")

if __name__ == '__main__':
    main()
