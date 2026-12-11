CXX = g++
CXXFLAGS = -O3 -std=c++17

all: bin/analyzer.exe

bin/analyzer.exe: src/main.cpp
	mkdir -p bin
	$(CXX) $(CXXFLAGS) src/main.cpp -o bin/analyzer.exe

clean:
	rm -rf bin
