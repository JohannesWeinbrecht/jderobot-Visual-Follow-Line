import HAL
import Frequency
import WebGUI
import numpy as np
from math import atan
import sys


HORIZON = 320

BOTTOM = 470

DELTA_Y = HORIZON - BOTTOM

STEERING_FACTOR = 0.01

def is_red(pixel) -> bool:
    if pixel[2] >= 180 and pixel[1] < 10 and pixel[0] < 10:
        return True
    return False

def get_horizon(img, shape) -> int:
    height, width, _ = shape

    for h in range(height):
        if is_red(img[h, width//2]):
            print(f"NEW HORIZON FOUND: {h}")
            return h
            

    print("DEFAULT HORIZON IS CHOOSEN")
    return HORIZON

def get_red_pixel(picture) -> tuple[float, float]:
    height, width, _ = picture.shape
    first_horizon = None
    last_horizon = None

    first_bottom = None
    last_bottom = None


    for h in range(height-1, HORIZON, -1):
        for w in range(width):
            pixel = picture[h, w]

            if is_red(pixel):
                if first_bottom is None:
                    first_bottom = w
                last_bottom = w

        if first_bottom is not None and last_bottom is not None:
            #print(f"Found line at height {h}")
            break

    for h in range(HORIZON, BOTTOM):    
        for w in range(width):
            pixel = picture[h, w]

            if is_red(pixel):
                if first_horizon is None:
                    first_horizon = w
                last_horizon = w
        if first_horizon is not None and last_horizon is not None:
            #print(f"Found line at height {h}")
            break

    middle_horizon = (last_horizon + first_horizon) / 2
    middle_bottom = (first_bottom + last_bottom) / 2

    print(f"first_h {first_horizon}, last_h {last_horizon}, middle_h {middle_horizon}")
    print(f"first_b {first_bottom}, last_h {last_bottom}, middle_b {middle_bottom}")

    return middle_horizon, middle_bottom


def get_steering(img):
    middle_horizon, middle_bottom = get_red_pixel(img)

    delta_x_off_center = X_MIDDLE - middle_bottom

    delta_x = middle_horizon - middle_bottom

    if delta_x < 0 and middle_bottom < X_MIDDLE or delta_x > 0 and middle_bottom > X_MIDDLE:
        print("Switch direction recognized, flipping sign")
        #delta_x *=-0.001
        delta_x = 0

    if middle_bottom is None or middle_horizon is None:
        return 0

    steering = STEERING_FACTOR * delta_x

    #if delta_x_off_center > 10:
    #    steering += delta_x_off_center

    print(
        f"see angle: {angle}, delta_x: {delta_x}, middle_horizon: {middle_horizon}, middle_bottom: {middle_bottom}"
    )
    

    return steering


def update(img, prev_v, prev_w, angle) -> tuple[float, float, float]:
    new_w = get_steering(img)
    
    return prev_v, new_w, angle



v = 4
w = 0
angle = 0

img = HAL.getImage()
WebGUI.showImage(img)
shape = img.shape

X_MIDDLE = shape[1]//2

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

HORIZON = get_horizon(img, shape)


while True:
    Frequency.tick(50)

    img = HAL.getImage()
    WebGUI.showImage(img)

    print(f"v: {v}, w: {w}, angle: {angle}")

    v, w, angle = update(img, v, w, angle)

    HAL.setV(v)
    HAL.setW(w)
   HAL.setW(w)
