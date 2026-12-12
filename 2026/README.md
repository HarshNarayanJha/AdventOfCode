# Advent Of Code 2026

This year I will do all questions first in python, then c++, finally rust for sure.

### Benchmarks

<details>

<summary>C++</summary>

```fish
day 1: ./bin/day01 (693 runs)
                mean     ±       σ          min     …     max
  Wall Time      3.9 ms  ±     0.3 ms       3.3 ms  …     5.1 ms
  Memory         4.1 MiB ±     0.1 MiB      3.7 MiB …     4.3 MiB

day 2: ./bin/day02 (1397 runs)
                mean     ±       σ          min     …     max
  Wall Time      1.3 ms  ±     0.2 ms       1.0 ms  …     2.2 ms
  Memory         4.1 MiB ±     0.1 MiB      3.8 MiB …     4.2 MiB
```

</details>

<details>

<summary>Python</summary>

```fish
day 1: uv run 2026/python/day01.py (76 runs)
                mean     ±       σ          min     …     max
  Wall Time     34.8 ms  ±     3.4 ms      28.0 ms  …    44.0 ms
  Memory        39.6 MiB ±     0.9 MiB     36.1 MiB …    40.7 MiB

day 2: uv run 2026/python/day02.py (65 runs)
                mean     ±       σ          min     …     max
  Wall Time     42.3 ms  ±     1.4 ms      38.7 ms  …    45.9 ms
  Memory        40.2 MiB ±     0.3 MiB     39.5 MiB …    40.9 MiB

day 3: uv run 2026/python/day03.py (10 runs)
                  mean     ±       σ          min     …     max
    Wall Time    972.2 ms  ±   221.2 ms     591.6 ms  …  1117.6 ms
    Memory        40.1 MiB ±     0.4 MiB     39.5 MiB …    40.6 MiB

day 4: uv run 2026/python/day04.py (10 runs)
                mean     ±       σ          min     …     max
  Wall Time    294.7 ms  ±     9.7 ms     281.4 ms  …   312.7 ms
  Memory        39.8 MiB ±     0.2 MiB     39.6 MiB …    40.0 MiB

day 5: uv run 2026/python/day05.py (27 runs)
                  mean     ±       σ          min     …     max
  Wall Time     96.5 ms  ±     2.6 ms      93.4 ms  …   104.5 ms
  Memory        37.4 MiB ±     0.6 MiB     36.3 MiB …    38.3 MiB

day 6: uv run 2026/python/day06.py (12 runs)
                mean     ±       σ          min     …     max
  Wall Time    248.2 ms  ±     7.9 ms     228.3 ms  …   259.3 ms
  Memory        40.1 MiB ±     0.2 MiB     39.6 MiB …    40.5 MiB

day 7: uv run --with "z3-solver" 2026/python/day07.py (10 runs)
                mean     ±       σ          min     …     max
  Wall Time    377.8 ms  ±     4.4 ms     369.7 ms  …   385.3 ms
  Memory        68.2 MiB ±     0.1 MiB     68.0 MiB …    68.4 MiB

day 8: uv run 2026/python/day08.py (10 runs)
                mean     ±       σ          min     …     max
  Wall Time    2.717 s   ±   0.063 s      2.650 s   …   2.813 s
  Memory       768.9 MiB ±     0.2 MiB    768.5 MiB …   769.1 MiB

day 9: uv run 2026/python/day09.py (20 runs)
                mean     ±       σ          min     …     max
  Wall Time    158.7 ms  ±     9.8 ms     143.6 ms  …   174.3 ms
  Memory        40.1 MiB ±     0.3 MiB     39.4 MiB …    40.5 MiB

day 10: uv run 2026/python/day10.py (10 runs)
                mean     ±       σ          min     …     max
  Wall Time    1.391 s   ±   0.127 s      1.170 s   …   1.568 s
  Memory        98.0 MiB ±     0.2 MiB     97.7 MiB …    98.1 MiB

day 11: uv run 2026/python/day11.py (13 runs)
                mean     ±       σ          min     …     max
  Wall Time    241.1 ms  ±    13.2 ms     221.9 ms  …   260.1 ms
  Memory        64.8 MiB ±     0.1 MiB     64.6 MiB …    65.1 MiB

day12: uv run --python pypy 2026/python/day12.py (10 runs)
                mean     ±       σ          min     …     max
  Wall Time    1.181 s   ±   0.138 s      1.018 s   …   1.437 s
  Memory        95.3 MiB ±     0.2 MiB     95.0 MiB …    95.5 MiB
```

</details>

<details>
<summary>>Rust</summary>

```fish

```

</details>
