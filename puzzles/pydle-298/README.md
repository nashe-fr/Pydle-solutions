# pydle-298

![Puzzle](puzzle.png)

## Solution ([solution.py](solution.py))

```python
for x in range(5):
  for y in range(5):
    c = "blue" if 0 < x < 4 and 0 < y < 4 else "black"
    s = "/" if x + y == 4 else ("." if x % 2 == 0 and y % 2 == 0 else "")
    pydle(x, y, s, c)
```

[Play Pydle](https://pydle.net/)
