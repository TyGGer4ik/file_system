import os
import sys


args = sys.argv[1:]

if len(args) == 0:
    print("It need at least one file")

else:
    for file in args:
        if os.path.exists(file) and os.path.isfile(file):
            with open(file, "r", encoding="utf-8") as f:
                for line in f:
                    print(line, end="")

        else:
            print(f"File with path '{file}' does not exist", end="\n")
