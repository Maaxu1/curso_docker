from typing import Final

import numpy as np
from numpy.typing import NDArray

SHARPEN_KERNEL: Final[NDArray[np.int16]] = np.asarray([
    [ 0, -1,  0],
    [-1,  5, -1],
    [ 0, -1,  0]
], dtype=np.int16)


def convolve(m: NDArray[np.int16]) -> NDArray[np.int16]:
    kernel = SHARPEN_KERNEL
    padded = np.pad(m, pad_width=1, mode='edge')
    result = np.zeros(shape=m.shape, dtype=np.float32)

    rows, cols = m.shape
    for row in range(rows):
        for col in range(cols):
            window = padded[row:row + 3, col:col + 3]
            result[row, col] = (window * kernel).sum()

    return np.clip(np.rint(result), 0, 255).astype(np.int16)
