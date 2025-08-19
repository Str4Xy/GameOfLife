import numpy as np
import cv2

data = np.zeros((100, 100), np.int8)
new_data = np.zeros((100, 100), np.int8)
living_cells = []


def read_in_img():
    # Read in image and convert to data array with just 0 and 1
    img = cv2.imread("input_images\\test1.png", cv2.IMREAD_GRAYSCALE)
    img = np.where(img > 0, 0, 1)

    global data
    data = img

    for i in range(100):
        for j in range(100):
            if data[i, j] == 1:
                living_cells.append([i, j])


def calculate_new_generation():
    cells_to_visit = living_cells.copy()
    living_cells.clear()

    while len(cells_to_visit) > 0:
        current_cell = cells_to_visit.pop()
        check_surrounding_cells(current_cell)

    global data, new_data
    data = new_data.copy()
    new_data = np.zeros((100, 100), np.int8)


def check_surrounding_cells(cell):
    for i in range(cell[0] - 1, cell[0] + 2):
        for j in range(cell[1] - 1, cell[1] + 2):
            if not is_out_of_bounds(i, j):
                is_cell_alive([i, j])


def is_cell_alive(cell):
    cell_state = data[cell[0]][cell[1]]
    # gets assigned to -cell_state, cause if it is 1, it should not be counted as a neighbour in next loop
    cell_count = -cell_state

    # determines cell_count excluding the own 1, if the current cell is already alive
    for i in range(cell[0] - 1, cell[0] + 2):
        for j in range(cell[1] - 1, cell[1] + 2):
            if not is_out_of_bounds(i, j) and data[i][j] == 1:
                cell_count = cell_count + 1

    # Checks if living cell stays alive
    if cell_state == 1:
        if 2 <= cell_count <= 3:
            give_life(cell)

    # Checks if dead cell gets revived
    if cell_state == 0:
        if cell_count == 3:
            give_life(cell)


def is_out_of_bounds(x, y):
    if x < 0 or y < 0 or x >= 100 or y >= 100:
        return True
    else:
        return False


def give_life(cell):
    new_data[cell[0]][cell[1]] = 1

    for i in range(len(living_cells)):
        if living_cells[i][0] == cell[0] and living_cells[i][1] == cell[1]:
            return

    living_cells.append([cell[0], cell[1]])
