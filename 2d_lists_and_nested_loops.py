#2D list example
number_grid = [
[1, 2, 3],
[4, 5, 6],
[7, 8, 9],
]

print(number_grid[0][0])

#nested loop example
number_grid = [
[1, 2, 3],
[4, 5, 6],
[7, 8, 9],
]

for row in number_grid:
    for col in row:
        print(col)
