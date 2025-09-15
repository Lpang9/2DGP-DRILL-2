from pico2d import *
import math

open_canvas(800, 600)

grass = load_image('grass.png')
character = load_image('character.png')

while True:
    x, y = 400, 90

    while (x < 800):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x += 2
        delay(0.01)

    while (y < 600):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y += 2
        delay(0.01)

    while (x > 0):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x -= 2
        delay(0.01)

    while (y > 90):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y -= 2
        delay(0.01)

    while (x < 400):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x += 2
        delay(0.01)

    c_x, c_y = 400, 345
    r = 255
    for degree in range(270, 630, 2):
        rad = math.radians(degree)
        x = c_x + r * math.cos(rad)
        y = c_y + r * math.sin(rad)
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(int(x), int(y))
        delay(0.01)