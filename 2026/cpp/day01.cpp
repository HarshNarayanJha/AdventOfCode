#include <algorithm>
#include <fstream>
#include <ios>
#include <iostream>
#include <map>
#include <sstream>
#include <vector>

using namespace std;

int part1();
int part2();

int main() {
  cout << part1() << endl;
  cout << part2() << endl;
}

int part1() {
  map<int, int> counter;
  ifstream file("../data/input01.txt", ios::in);

  string line;

  while (getline(file, line)) {
    istringstream iss(line);
    int value;

    if (iss >> value) {
      ++counter[value];
    }
  }
  file.close();

  vector<pair<int, int>> counterVec(counter.begin(), counter.end());
  sort(
      counterVec.begin(), counterVec.end(),
      [](const auto &lhs, const auto &rhs) { return lhs.second > rhs.second; });

  return counterVec[0].first * counterVec[1].first * counterVec[2].first;
}

int part2() {
  map<int, int> counter;
  ifstream file("../data/input01.txt", ios::in);

  string line;

  while (getline(file, line)) {
    istringstream iss(line);
    int value;

    if (iss >> value) {
      ++counter[value];
    }
  }
  file.close();

  vector<pair<int, int>> counterVec(counter.begin(), counter.end());
  sort(
      counterVec.begin(), counterVec.end(),
      [](const auto &lhs, const auto &rhs) { return lhs.second < rhs.second; });

  return counterVec[0].first * counterVec[1].first * counterVec[2].first;
}
