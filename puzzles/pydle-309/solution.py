c = "bwwwwwbwgwwwgggwgggwwwgww"
d = {"b": "brown", "w": "white", "g": "zinc"}
#wth is zinc bro, took me 15minutes to guess that
g = {0: "╱", 6: "╱", 21: "⚡️"}
for i, k in enumerate(c):
    pydle(i % 5, i // 5, g.get(i, ""), d[k])
