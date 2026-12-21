# pydle-301

![Puzzle](puzzle.png)

## Solution ([solution.py](solution.py))

```python
E=["","🪨","🐑","☀️"]
S="0000301200201201201201201"
for i in range(25):
 x,y=i%5,i//5
 pydle(x,y,E[int(S[i])],"blue"if y==0 or y==1 and x in(0,4)else"green")
```
had to be a bit creative on this one, too many characters in my original solution

[Play Pydle](https://pydle.net/)
