#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <unordered_map>

int main(int argc, char* argv[]) {
    if (argc < 2) {
        std::cerr << "Usage: analyzer <logfile.csv>\n";
        return 1;
    }
    std::ifstream file(argv[1]);
    if (!file.is_open()) return 1;
    std::unordered_map<std::string, int> counts;
    std::string line;
    while (std::getline(file, line)) {
        size_t p1 = line.find(',');
        if (p1 == std::string::npos) continue;
        size_t p2 = line.find(',', p1 + 1);
        if (p2 == std::string::npos) continue;
        size_t p3 = line.find(',', p2 + 1);
        if (p3 == std::string::npos) continue;
        size_t p4 = line.find(',', p3 + 1);
        if (p4 == std::string::npos) continue;
        size_t p5 = line.find(',', p4 + 1);
        std::string status = (p5 == std::string::npos) ? line.substr(p4 + 1) : line.substr(p4 + 1, p5 - p4 - 1);
        counts[status]++;
    }
    return 0;
}

