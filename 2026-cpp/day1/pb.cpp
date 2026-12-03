#include <algorithm>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>

using namespace std;

int main() {
    ifstream file("input.txt");
    string line;

    map<int, int> freq;

    while (getline(file, line)) {
        freq[stoi(line)]++;
    }

    vector<pair<int, int>> v(freq.begin(), freq.end());

    sort(v.begin(), v.end(), [](auto a, auto b) { return a.second < b.second; });

    long long res = 1;

    for (int i = 0; i < 3; i++) {
        res *= v[i].first;
    }

    cout << res << endl;
}
