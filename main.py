import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
import matplotlib.animation as anim


WIDTH = 50
colors = ["#ffffcc", "#a1dab4", "#41b6c4", "#2c7fb8", "#253494"]

fig = plt.figure(figsize=(10, 10))   

cmap = ListedColormap([colors[0], colors[3]])

grid = np.random.randint(0, 2, (WIDTH, WIDTH))
print(grid)
im = plt.imshow(grid, cmap=cmap)
plt.grid(True)

       
       
def count_small_grid(old_grid, i, j):
    count = 0
    rows, cols = old_grid.shape

    if i - 1 >= 0 and j - 1 >= 0 and old_grid[i-1][j-1] == 1:
        count += 1

    if i - 1 >= 0 and old_grid[i-1][j] == 1:
        count += 1

    if i - 1 >= 0 and j + 1 < cols and old_grid[i-1][j+1] == 1:
        count += 1


    if j - 1 >= 0 and old_grid[i][j-1] == 1:
        count += 1

    if j + 1 < cols and old_grid[i][j+1] == 1:
        count += 1


    if i + 1 < rows and j - 1 >= 0 and old_grid[i+1][j-1] == 1:
        count += 1

    if i + 1 < rows and old_grid[i+1][j] == 1:
        count += 1

    if i + 1 < rows and j + 1 < cols and old_grid[i+1][j+1] == 1:
        count += 1

    return count 
    

def check_alive(old_grid, i, j, status):
    count = 0;
    # if the block status is live check for survival
    # return true or false
    if status == 1:
        count = count_small_grid(old_grid, i, j)
        
        if count == 2 or count == 3:
            return True
        else:
            return False
    
    else:
    # if block is dead check for birth
    # return true or false
        count = count_small_grid(old_grid, i, j)
        
        if count != 3:
            return False
        else:
            return True
    
    

def next_generation(old_grid):
    new_grid = np.zeros_like(old_grid)
    for i in range(WIDTH):
        for j in range(WIDTH):
            
            if check_alive(old_grid, i, j, old_grid[i][j]) != True:
                new_grid[i][j] = 0 
            else:
                new_grid[i][j] = 1
                
                
    return new_grid
                
           

def update(frame):
    global grid
    grid = next_generation(grid)
    im.set_data(grid) 
    return [im]

ani = anim.FuncAnimation(fig, update, interval=200, blit=True)
plt.show()    