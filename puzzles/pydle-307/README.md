# pydle-307

![Puzzle](puzzle.png)

## Solution ([solution.py](solution.py))

```python
c="bbpbybpppbpprppgpppgggpgg"
d={"b":"blue","p":"pink","y":"yellow","r":"red","g":"green"}
for i,k in enumerate(c):pydle(i%5,i//5,"⠿"*(i==4)+"╱"*(i in(8,12)),d[k])
```

[Play Pydle](https://pydle.net/)
