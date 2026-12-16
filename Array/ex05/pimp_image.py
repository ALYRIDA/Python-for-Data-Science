import numpy as np
import matplotlib.pyplot as plt


def _check_array(array) -> bool:
    """Validate that array is a non-empty 3-channel RGB NumPy array."""
    if not isinstance(array, np.ndarray) or array.ndim != 3:
        print("Error: input must be a 3D NumPy array")
        return False
    if array.shape[2] != 3 or array.size == 0:
        print("Error: input image must have shape (H, W, 3)")
        return False
    return True


def show(array, title: str):
    """Display an image array with the given title."""
    plt.title(title)
    plt.imshow(array)
    plt.show()


def ft_invert(array: np.ndarray) -> np.ndarray | None:
    """Inverts the color of the image received."""
    if not _check_array(array):
        return None
    try:
        inverted = 255 - array
        show(inverted, "inverted")
        return inverted
    except Exception as e:
        print(f"Error: {e}")
        return None


def ft_red(array: np.ndarray) -> np.ndarray | None:
    """Keeps only the red channel of the image received."""
    if not _check_array(array):
        return None
    try:
        red = array.copy()
        red[:, :, 1] = red[:, :, 1] * 0
        red[:, :, 2] = red[:, :, 2] * 0
        show(red, "red")
        return red
    except Exception as e:
        print(f"Error: {e}")
        return None


def ft_green(array: np.ndarray) -> np.ndarray | None:
    """Keeps only the green channel of the image received."""
    if not _check_array(array):
        return None
    try:
        green = array.copy()
        green[:, :, 0] = green[:, :, 0] - green[:, :, 0]
        green[:, :, 2] = green[:, :, 2] - green[:, :, 2]
        show(green, "green")
        return green
    except Exception as e:
        print(f"Error: {e}")
        return None


def ft_blue(array: np.ndarray) -> np.ndarray | None:
    """Keeps only the blue channel of the image received."""
    if not _check_array(array):
        return None
    try:
        blue = array.copy()
        blue[:, :, 0] = 0
        blue[:, :, 1] = 0
        show(blue, "blue")
        return blue
    except Exception as e:
        print(f"Error: {e}")
        return None


def ft_grey(array: np.ndarray) -> np.ndarray | None:
    """Turns the image received into shades of grey."""
    if not _check_array(array):
        return None
    try:
        grey = array.copy()
        average = np.sum(array / 3, axis=2)
        grey[:, :, 0] = average
        grey[:, :, 1] = average
        grey[:, :, 2] = average
        show(grey, "grey")
        return grey
    except Exception as e:
        print(f"Error: {e}")
        return None


def main():
    """Run sample filter test when executed directly."""
    try:
        print(ft_invert.__doc__)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
