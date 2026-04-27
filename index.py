# Banker's Algorithm - Improved Version

p = 5
r = 3

# Allocation Matrix
alloc = [[0, 1, 0],
         [2, 0, 0],
         [3, 0, 2],
         [2, 1, 1],
         [0, 0, 2]]

# Maximum Matrix
maxm = [[7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3]]

# Available Resources
avail = [3, 3, 2]

# Need Matrix
need = [[0] * r for i in range(p)]

for i in range(p):
    for j in range(r):
        need[i][j] = maxm[i][j] - alloc[i][j]

print("NEED MATRIX:")
for i in range(p):
    print("P", i, ":", need[i])

finish = [0] * p
safe = []
work = avail.copy()

while len(safe) < p:
    found = False

    for i in range(p):
        if finish[i] == 0:
            if all(need[i][j] <= work[j] for j in range(r)):
                print("\nProcess P", i, "is executing")

                for j in range(r):
                    work[j] += alloc[i][j]

                print("Available Resources after P", i, ":", work)

                safe.append(i)
                finish[i] = 1
                found = True

    if not found:
        break

# Output Result
if len(safe) == p:
    print("\nSystem is in Safe State")
    print("Safe Sequence: ", end="")
    for i in safe:
        print("P" + str(i), end=" ")
else:
    print("\nSystem is not in Safe State")