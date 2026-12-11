@echo off
if not exist bin mkdir bin
g++ -O3 -std=c++17 src/main.cpp -o bin/analyzer.exe
@echo Build complete: bin/analyzer.exe
