"""Print dimensions and transparency-channel details for element PNG assets."""

import cv2

images = ["fire", "water", "air"]

for name in images:
    image = cv2.imread(
        f"assets/images/{name}.png",
        cv2.IMREAD_UNCHANGED
    )

    if image is None:
        print(f"{name}: Could not load image")
        continue

    print(f"\n{name.upper()}")
    print("Shape:", image.shape)
    print("Has transparency:", image.shape[2] == 4)
