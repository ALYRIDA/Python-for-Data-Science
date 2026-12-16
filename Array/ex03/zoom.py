import matplotlib.pyplot as plt
from load_image import ft_load


def main():
    """Load animal.jpeg, print pixel info, zoom, and display the result."""
    try:
        image = ft_load("animal.jpeg")
        if image is None:
            return
        print(image)
        zoom = image[100:500, 450:850, 0:1]
        if zoom.size == 0:
            raise ValueError("sliced image is empty")
        print("New shape after slicing:", zoom.shape)
        print(zoom)
        plt.imshow(zoom[:, :, 0], cmap="gray")
        plt.show()
    except KeyboardInterrupt:
        print("Keyboard stopped by the user")
    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
