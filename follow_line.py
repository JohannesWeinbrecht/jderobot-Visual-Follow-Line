import HAL
import Frequency
import WebGUI
import numpy as np
from math import atan
import sys


HORIZON = 320

BOTTOM = 470

DELTA_Y = HORIZON - BOTTOM

STEERING_FACTOR = 0.006



def get_red_pixel(picture) -> tuple[float, float]:
    height, width, _ = picture.shape
    first_horizon = None
    last_horizon = 0

    first_bottom = None
    last_bottom = 0

    for w in range(width):
        pixel = picture[BOTTOM, w]

        if pixel[2] >= 180 and pixel[1] < 10 and pixel[0] < 10:
            if first_bottom is None:
                first_bottom = w
            last_bottom = w

    for w in range(width):
        pixel = picture[HORIZON, w]

        if pixel[2] >= 180 and pixel[1] < 10 and pixel[0] < 10:
            if first_horizon is None:
                first_horizon = w
            last_horizon = w

    middle_horizon = (last_horizon + first_horizon) / 2
    middle_bottom = (first_bottom + last_bottom) / 2

    print(f"first_h {first_horizon}, last_h {last_horizon}, middle_h {middle_horizon}")
    print(f"first_b {first_bottom}, last_h {last_bottom}, middle_b {middle_bottom}")

    return middle_horizon, middle_bottom


def get_steering(img):
    middle_horizon, middle_bottom = get_red_pixel(img)

    delta_x = middle_horizon - middle_bottom

    if middle_bottom is None or middle_horizon is None:
        steering = old_w * 1.3
    else:
        steering = STEERING_FACTOR * delta_x

    print(
        f"see angle: {angle}, delta_x: {delta_x}, middle_horizon: {middle_horizon}, middle_bottom: {middle_bottom}"
    )

    return steering


def update(img, prev_v, prev_w, angle) -> tuple[float, float, float]:
    old_w = w
    new_w = get_steering(img)
    
    return prev_v, new_w, angle



v = 2
w = 0
angle = 0
old_w = w

img = HAL.getImage()
WebGUI.showImage(img)
shape = img.shape
print(f"shape {shape}")
print(f"0, 0 {img[0,0]}")
print(img[0, shape[1] - 1])
print(img[shape[0] - 1, 0])
print(img[shape[0] - 1, shape[1] - 1])
print(img[shape[0] - 1, (shape[1] - 1) // 2])
print("Horizon and Bottom test:")
print(f"Horizon Color: {img[HORIZON, (shape[1]-1)//2]}")
print(f"Bottom Color: {img[BOTTOM, (shape[1]-1)//2]}")
get_steering(img)


while True:
    Frequency.tick(50)

    img = HAL.getImage()
    WebGUI.showImage(img)

    shape = img.shape
    # print(f"shape {shape}")
    # print(f"0, 0 {img[0,0]}")
    # print(img[0, shape[1]-1])
    # print(img[shape[0]-1, 0])
    # print(img[shape[0]-1, shape[1]-1])
    # print(img[shape[0]-1, (shape[1]-1)//2])

    print(f"v: {v}, w: {w}, angle: {angle}")

    v, w, angle = update(img, v, w, angle)

    HAL.setV(v)
    HAL.setW(w)
