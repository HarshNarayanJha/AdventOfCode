# 2026 Day 03

At first part 1 seemed a bit hard, but in front of part 2, part 1 is very easy actually.

### Part 1

Need to count grid aligned squares formed by `#` on a `.`-ed grid. Pretty easy.

- Traverse the grid in ordered fashion
- When hit a `#`, scan ahead in the same row to find the next `#`
- If found, calc the distance, and if
  - At same distance down the grid, another `#` exist.
  - and one more `#` to the top of the last one at the same distance
- congrats, we have a square.

Some considerations

- make sure to check for out of bounds indices

### Part 2

This blew my mind when I first read it. We are still counting squares, but now they can be rotated. Absolutely horrifying.

At it's core, yes, we can rotate a grid drawing. The formula follows:

$$
x' = x\*cos(\theta) - y\*sin(\theta)
y' = x\*sin(\theta) + y\*cos(\theta)
$$

However, not to my surprise, this didn't work. After spending almost an hour on this, I realized the original approach I was taking is better.
I will not cover this approach any more, as I got broken results. The code is still commented in the file if anyone want's to give it a read.

After that, a directional-split dx dy approach saved my day.

- Same as part 1, traverse and stop on the first `#`
- Then scan the row for the next one, but instead of stopping at the last cell....
- Switch to the row below and continue the scan from the same column index.
- Keep doing this till the last row.

- This easily handles the cases for skew/rotated squares.
- Now when we find one `#` cell, calculate the `dx` and `dy` values.
- Using the same logic, find the other 2 points, and then count it as a valid square.

The corners are

```python
corners = {(i, j), (i_idx, j_idx), (i_idx + dy, j_idx - dx), (i_idx + dy - dx, j_idx - dx - dy)}
```

I did not know this, I just derived it from experimentation and diagrams. It then magically worked for every case after that.

Some considerations

- Out of bounds check still needed, but
- A problem after handling rotation occurred, I was counting more squared than needed.
- This was due to the cyclic nature of my code, which counting ABCD and then BCDA or CDAB as 3 different squares.

I unnecessarily stored each squares's points in a set in part 1, which actually became helpful in part 2. I needed to count the same points as one square.
Since tuple's can't do this, I had two options

1. Write another piece of algo to detect this
2. Simply store them sorted, so stable ordering automatically removes duplicates from the set.
3. Use a frozenset, which is an unordered collection of unique elements

Under my tests, using `sorted` before adding to the set was a tenth of a second faster than using `frozenset`.

---

Pretty good problem, especially part 2
