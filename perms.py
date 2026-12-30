import sys
from itertools import permutations

def main(filename):
    a = []
    with open(filename, "r") as f:
        for line in f:
            for word in line.split():
                a.append(word)

    with open("results.txt", "w") as fe:
        for n in range(1, len(a) + 1): #modify this depending on target size. If a is big , the file size will be humongous and will mess up your system - personal experience
            for p in permutations(a, n):
                fe.write("".join(p) + "\n")

if __name__ == "__main__":
    main(sys.argv[1]) 
