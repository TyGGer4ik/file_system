import sys

c = 0
for arg in sys.argv[1:]:
    if len(arg) % 3 == 0:
        c += 1

print(c)
