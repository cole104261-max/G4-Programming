"""
Filename: <3x3_Grid_Calculator.py>
Author: <Schuyler, Cole>
Created: <12/11/2026>
Instructor: Burgess
"""

a = 0

sum = 45

m = 1

grid = [
      [1,2,3],
      [4,5,6],
      [7,8,9]
       ]
#print(grid)
for i in range(len(grid)):
    for j in range(len(grid[i])):
        print(grid[i][j], end=" ")
    print()

for a in range(len(grid)):
    for m in range(len(grid[a])):
        print(grid[a][m], end=" ")
    print()