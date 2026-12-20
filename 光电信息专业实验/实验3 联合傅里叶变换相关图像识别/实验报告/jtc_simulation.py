"""用理想矩形验证联合变换相关。坐标和尺寸均以计算像素为单位。"""

import numpy as np


GRID = 256
CENTER = GRID // 2
SEPARATION = 80


def place_rectangle(image, center_x, width, height):
    left = CENTER + center_x - width // 2
    top = CENTER - height // 2
    image[top : top + height, left : left + width] = 1


def measure_right_order(width, height, shift_x):
    joint_input = np.zeros((GRID, GRID))
    place_rectangle(joint_input, -SEPARATION // 2, 32, 16)
    place_rectangle(joint_input, SEPARATION // 2 + shift_x, width, height)
    spectrum = np.abs(np.fft.fft2(joint_input)) ** 2
    correlation = np.fft.fftshift(np.fft.ifft2(spectrum)).real
    # x >= 50 excludes the central autocorrelation and keeps the right-order maximum.
    right_order = correlation[:, CENTER + 50 :]
    peak = right_order.max()
    rows, columns = np.where(np.isclose(right_order, peak, rtol=0, atol=1e-8))
    x_range = (int(columns.min()) + 50, int(columns.max()) + 50)
    y_range = (int(rows.min()) - CENTER, int(rows.max()) - CENTER)
    normalized_peak = peak / np.sqrt(32 * 16 * width * height)
    return x_range, y_range, normalized_peak


def main():
    examples = [
        ('same', 32, 16, 0),
        ('shift +8', 32, 16, 8),
        ('rotate 90 degrees', 16, 32, 0),
        ('scale 1/2', 16, 8, 0),
        ('scale 3/2', 48, 24, 0),
    ]
    for label, width, height, shift in examples:
        x_range, y_range, peak = measure_right_order(width, height, shift)
        print(f'{label:18} x={x_range} y={y_range} peak={peak:.3f}')


if __name__ == '__main__':
    main()
