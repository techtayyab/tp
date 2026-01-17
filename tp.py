import sys

# Read the limit from command-line argument
n = int(sys.argv[1])

for i in range(1, n + 1):
    print(i, i*i, i*i*i)
