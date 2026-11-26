import math
from cadquery import func as cf

def clutch_brick(length, width, height, stud_d, stud_h, spacing):
    part = cf.box(length, width, height)
    stud = cf.cylinder(d=stud_d, h=stud_h)

    x_positions = [(i - 1.5) * spacing for i in range(4)]
    y_positions = [(j - 0.5) * spacing for j in range(2)]

    for x in x_positions:
        for y in y_positions:
            part = part + stud.moved(x=x, y=y, z=height)

    return part

brick = clutch_brick(15.6, 7.8, 9.6, 4.8, 1.7, 8.0)
expected = 15.6 * 7.8 * 9.6 + 8 * math.pi * (4.8 / 2) ** 2 * 1.7
assert abs(brick.Volume() - expected) < 0.5
brick.exportStl("brick.stl")
