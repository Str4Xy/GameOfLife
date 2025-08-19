import pygame
import logic

background_color = (255, 255, 255)


def main():
    create_window()
    logic.read_in_img()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        render()
        logic.calculate_new_generation()


def create_window():
    (width, height) = (1000, 1000)

    global screen
    screen = pygame.display.set_mode((width, height))
    screen.fill(background_color)
    pygame.display.flip()


def render():
    global screen
    screen.fill(background_color)

    for i in range(len(logic.living_cells)):
        pixel = logic.living_cells[i]
        paint_pixel_area(pixel[0] * 10, pixel[1] * 10)

    pygame.display.update()


def paint_pixel_area(x, y):
    global screen

    for i in range(x, x + 10):
        for j in range(y, y + 10):
            screen.set_at((i, j), (0, 0, 0))


if __name__ == '__main__':
    main()
