import os
import random

def generate_csv(filename, num_rows):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    statuses = ['200', '201', '301', '400', '404', '500', '502', '503']
    methods = ['GET', 'POST', 'PUT', 'DELETE']
    endpoints = ['/api/v1/users', '/index.html', '/login', '/about', '/api/v1/data', '/contact']
    
    print(f"Generating {filename} with {num_rows} rows...")
    with open(filename, 'w', encoding='utf-8') as f:
        for i in range(num_rows):
            timestamp = f"2026-03-{random.randint(1,28):02d}T{random.randint(0,23):02d}:{random.randint(0,59):02d}:{random.randint(0,59):02d}Z"
            ip = f"192.168.{random.randint(0,255)}.{random.randint(0,255)}"
            method = random.choice(methods)
            endpoint = random.choice(endpoints)
            status = random.choice(statuses)
            size = random.randint(100, 5000)
            f.write(f"{timestamp},{ip},{method},{endpoint},{status},{size}\n")

if __name__ == '__main__':
    generate_csv('08_cpp-performance-analyzer/data/small.csv', 10000)
    generate_csv('08_cpp-performance-analyzer/data/medium.csv', 100000)
    generate_csv('08_cpp-performance-analyzer/data/large.csv', 1000000)
    print("Data generation complete.")
