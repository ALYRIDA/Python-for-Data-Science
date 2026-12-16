import matplotlib.pyplot as plt
from load_image import ft_load
import numpy as np


def ft_rotate(matrix):
    """Manually transpose a 2D matrix without using library transpose."""
    if len(matrix) == 0 or len(matrix[0]) == 0:
        raise ValueError("matrix must be a non-empty 2D array")
    row = len(matrix)
    col = len(matrix[0])
    result = []
    for i in range(col):
        new_row = []
        for j in range(row):
            new_row.append(matrix[j][i])
        result.append(new_row)
    return result


def main():
    """Load animal.jpeg, slice a square, transpose it, and display it."""
    try:
        image = ft_load("animal.jpeg")
        if image is None:
            return
        zoom = image[100:500, 450:850, 0:1]
        if zoom.size == 0:
            raise ValueError("sliced image is empty")
        print(f"The shape of image is: {zoom.shape}")
        print(zoom)
        flat = zoom[:, :, 0]
        rotated = np.array(ft_rotate(flat))
        print(f"New shape after Transpose: {rotated.shape}")
        print(rotated)
        plt.imshow(rotated, cmap="gray")
        plt.show()
    except KeyboardInterrupt:
        print("Keyboard stopped by the user")
    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
