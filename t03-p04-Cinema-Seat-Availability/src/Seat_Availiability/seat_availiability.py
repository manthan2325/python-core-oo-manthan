grid = [
    [1,0,1],
    [0,0,1],
    [1,1,0]
]

free = []

for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] == 0:
            value = chr(65+i) + str(j+1)
            free.append(value)

row = []

for i in grid:
    booked = sum(i)
    total = len(i)

    percentage = (booked/ total) * 100
    row.append(round(percentage,1))


print(free)
print(row)
