#include <fstream>
#include <iostream>

using namespace std;

int main() {
    ifstream file("input.txt");
    string line;
    string colors = "roygbv";

    getline(file, line);

    int pos = 0;
    int total = 0;

    for (char c : line) {
        int target = colors.find(c);
        int distance = (target - pos + 6) % 6;

        if (distance == 0) {
            distance = 6;
        }

        total += distance;
        pos = target;
    }

    cout << total << endl;
}
