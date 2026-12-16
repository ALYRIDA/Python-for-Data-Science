from PIL import Image
import numpy as np


def ft_load(path: str) -> np.ndarray | None:
    """Load an image, print its shape, and return its RGB array."""
    if not isinstance(path, str) or path.strip() == "":
        print("Error: path must be a non-empty string")
        return None
    if not path.lower().endswith((".jpeg", ".jpg")):
        print("Error: file should be a .jpeg or .jpg")
        return None
    try:
        with Image.open(path) as img:
            arr = np.array(img.convert("RGB"))
    except FileNotFoundError:
        print(f"Error: file '{path}' not found")
        return None
    except Exception as e:
        print(f"Error: cannot load image: {e}")
        return None
    print(f"The shape of image is: {arr.shape}")
    return arr


def main():
    """Run sample test for ft_load."""
    try:
        array = ft_load("landscape.jpg")
        if array is None:
            return
        print(array)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
