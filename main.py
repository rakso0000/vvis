a = open("input.txt", "r")
b = open("output.txt", "w")
d  = {}
text = a.read()
words = text.split()
for word in words:
    print(d.get(word, 0), end = " ", file = b)
    d[word] = d.get(word, 0) + 1
a.close()
b.close()
    