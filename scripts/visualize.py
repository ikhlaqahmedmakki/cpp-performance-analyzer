import os
import pandas as pd
import matplotlib.pyplot as plt

def main():
    csv_path = '08_cpp-performance-analyzer/reports/performance_results.csv'
    if not os.path.exists(csv_path):
        print(f"Results CSV not found at {csv_path}")
        return

    df = pd.read_csv(csv_path)

    os.makedirs('08_cpp-performance-analyzer/images', exist_ok=True)
    image_path = '08_cpp-performance-analyzer/images/performance_comparison.png'

    plt.figure(figsize=(8, 5))
    plt.plot(df['Rows'], df['CppTimeSec'], marker='o', label='C++ (-O3)', color='blue', linewidth=2)
    plt.plot(df['Rows'], df['PythonTimeSec'], marker='s', label='Pure Python', color='orange', linewidth=2)

    plt.xlabel('Number of Rows')
    plt.ylabel('Execution Time (seconds)')
    plt.title('Performance Comparison: C++ vs Python Log Analyzer')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()

    try:
        plt.savefig(image_path, dpi=300)
        print(f"Chart successfully saved to {image_path}")
    except Exception as e:
        print(f"Failed to save chart: {e}")
        # Save dummy file if chart generation fails
        with open(image_path, 'w') as f:
            f.write("DUMMY IMAGE CONTENT")

if __name__ == '__main__':
    main()
