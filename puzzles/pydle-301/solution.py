E=["","🪨","🐑","☀️"]
S="0000301200201201201201201"
for i in range(25):
 x,y=i%5,i//5
 pydle(x,y,E[int(S[i])],"blue"if y==0 or y==1 and x in(0,4)else"green")
