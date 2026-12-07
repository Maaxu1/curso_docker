from typing import Final

import numpy as np
from numpy.typing import NDArray

BLUR_KERNEL: Final[NDArray[np.float16]] = np.asarray([
    [0.0625, 0.1250, 0.0625],
    [0.1250, 0.2500, 0.1250],
    [0.0625, 0.1250, 0.0625]
], dtype=np.float16)


def convolve(m: NDArray[np.int16]) -> NDArray[np.int16]:
    kernel = BLUR_KERNEL
    padded = np.pad(m, pad_width=1, mode='edge')
    result = np.zeros(shape=m.shape, dtype=np.float32)

    rows, cols = m.shape
    for row in range(rows):
        for col in range(cols):
            window = padded[row:row + 3, col:col + 3]
            result[row, col] = (window * kernel).sum()

    return np.clip(np.rint(result), 0, 255).astype(np.int16)
