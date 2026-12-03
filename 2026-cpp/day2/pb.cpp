#include <array>
#include <fstream>
#include <iostream>
#include <string>

using namespace std;

int main() {
    ifstream file("input.txt");
    string line;

    getline(file, line);

    array<int, 6> freq{};

    for (char c : line) {
        switch (c) {
        case 'r':
            freq[0]++;
            break;
        case 'o':
            freq[1]++;
            break;
        case 'y':
            freq[2]++;
            break;
        case 'g':
            freq[3]++;
            break;
        case 'b':
            freq[4]++;
            break;
        case 'v':
            freq[5]++;
            break;
        }
    }

    int pos = 0;  // Start at red
    long long distance = 0;
    int remaining = line.size();

    while (remaining > 0) {
        for (int d = 6; d >= 1; d--) {
            int next = (pos + d) % 6;

            if (freq[next] > 0) {
                distance += d;
                freq[next]--;
                pos = next;
                remaining--;
                break;
            }
        }
    }

    cout << distance << '\n';

    return 0;
}
