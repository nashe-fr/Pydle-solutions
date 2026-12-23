# pydle-303

![Puzzle](puzzle.png)

## Solution ([solution.py](solution.py))

```python
r = range(5)
for y in r:
    for x in r:
        c = "blue" if y >= 3 else "orange" if y in (1, 2) and 0 < x < 4 else "teal"
        if (x, y) == (2, 2):
            c = "yellow"
        pydle(x, y, "⛵" if (x, y) == (2, 3) else "", c)
```

[Play Pydle](https://pydle.net/)
