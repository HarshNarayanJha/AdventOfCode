# 2026 Day 02

This feels ike a heavy step up from day 1, honestly.

### Part 1

Basically there's an endless sequence of waypoints in order. A given code instructs a robot to move ahead to the next waypoint of that color.
This consumes steps equal to the amount robot moves.

This part asks to calculate the total travel distance.

### Part 2

Here things get a little interesting. Last part gave us the code and asked to calculate total distance.
This part however, asks to rearrange the code to maximize the travel distance. Pretty solid optimization problem.

The basic idea here is moving from the same to the same color yields the most distance, if the color is available, otherwise the next farthest color.

I solved this in 2 different approaches.

Pythonic

- keep the frequency map of all colors in the code, and use the next most favorable color, reducing it's count in frequency map.
- The next favorable color is basically the reverse order of the given sequence (yielding most distance).

C++

- it is kindof like insertion sort or similar
- since all codes must start ar `r`, swap first letter, if not `r` with the first upcoming `r`, and seek the reverse pattern upto `r`.
- for the choice of next character, find one character ahead of this with the highest distance, if not found, the next, if not the next etc.
- swap that index with the next character, and keep doing this

And yes, this worked well.

---

Fun problem!
