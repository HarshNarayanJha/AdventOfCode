#include <algorithm>
#include <cstddef>
#include <fstream>
#include <iostream>
#include <utility>
#include <vector>

using namespace std;

struct cycle {
private:
  vector<char> vec{};
  int i{0};

public:
  cycle(string input) { vec.assign(input.begin(), input.end()); }

  char next() {
    char val = vec[i];
    i = (i + 1) % vec.size();
    return val;
  }

  char peek() { return vec[i]; }
};

int part1();
int part2();

int main() {
  cout << part1() << endl;
  cout << part2() << endl;
}

int part1() {
  ifstream file{"../data/input02.txt"};
  string code;

  getline(file, code);

  int steps{0};
  cycle pattern{"roygbv"};

  for (const auto &x : code) {
    int dist{0};

    while (pattern.next() != x) {
      dist += 1;
    }

    steps += dist + 1;
  }

  return steps - 1;
}

void rearrange_code(string &code) {
  // cout << "INPUT: " << code << endl;
  cycle pattern{"vbgyor"};

  if (code[0] != 'r') {
    size_t ridx = code.find('r', 0);
    if (ridx != string::npos) {
      swap(code[0], code[ridx]);
    }
  }

  do {
    pattern.next();
  } while (pattern.peek() != code[0]);

  // cout << "Rotate peek: " << pattern.peek() << endl;

  char curr{};
  for (size_t i = 0; i < code.size() - 1; i++) {
    curr = code[i];
    size_t idx{};

    // cout << "Loop: " << i << ", curr: " << curr << endl;
    while ((idx = code.find(curr, i + 1)) == string::npos) {
      curr = pattern.next();
      // cout << "Couldn't find, next " << curr << endl;
    }

    // cout << "Swapping" << endl;
    swap(code[i + 1], code[idx]);

    // cout << code << endl;
  }

  // cout << "Resulting: " << code << endl;
}

int part2() {
  ifstream file{"../data/input02.txt"};
  string code;

  getline(file, code);
  rearrange_code(code);

  int steps{0};
  cycle pattern{"roygbv"};
  pattern.next();

  for (const auto &x : code) {
    int dist{0};
    // cout << "Locating: " << x << endl;

    while (pattern.next() != x) {
      dist += 1;
      // cout << "Found " << pattern.peek() << ", Dist: " << dist << endl;
    }

    steps += dist + 1;
    // cout << "Steps so far: " << steps << endl;
  }

  return steps;
}
