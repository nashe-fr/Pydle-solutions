# pydle-296

![Puzzle](puzzle.png)

## Solution ([solution.py](solution.py))

```python
for x in range(5):
  for y in range(5):
    c = (
        "black"
        if x in (1, 3) and y in (2, 3)
        else "orange"
        if y in (0,0)
        else "orange"
        if x in (0, 4) and y in (1, 4)
        else "pink"
    )
    pydle(x, y, "", c)
```

[Play Pydle](https://pydle.net/)
