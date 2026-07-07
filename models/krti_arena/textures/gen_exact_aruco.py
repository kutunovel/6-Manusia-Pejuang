import cv2
import numpy as np
import os

matrices = {
    1: [
        [1, 1, 1, 0, 1],
        [0, 0, 0, 1, 0],
        [1, 0, 0, 1, 1],
        [0, 0, 0, 0, 1],
        [1, 0, 1, 1, 0]
    ],
    2: [
        [1, 0, 1, 1, 1],
        [0, 1, 0, 0, 1],
        [0, 1, 1, 0, 1],
        [1, 1, 0, 0, 0],
        [1, 0, 1, 0, 1]
    ],
    3: [
        [1, 0, 1, 1, 1],
        [0, 1, 0, 0, 1],
        [0, 1, 1, 0, 0],
        [1, 0, 1, 0, 1],
        [0, 1, 1, 0, 1]
    ],
    4: [
        [1, 0, 1, 1, 1],
        [0, 1, 0, 0, 0],
        [0, 0, 1, 1, 1],
        [1, 0, 1, 0, 1],
        [0, 1, 1, 0, 1]
    ]
}

out_dir = '/home/ubuntu/ros2_ws/src/krti_vtol/models/unified_platform/textures'

for i in range(1, 5):
    grid = np.zeros((7, 7), dtype=np.uint8)
    inner = np.array(matrices[i], dtype=np.uint8)
    grid[1:6, 1:6] = inner * 255
    
    # Flip vertically to match Blender's UV coordinate system (V=0 at bottom)
    grid = np.flipud(grid)
    
    img = cv2.resize(grid, (210, 210), interpolation=cv2.INTER_NEAREST)
    cv2.imwrite(os.path.join(out_dir, f'aruco_{i}.png'), img)
    print(f"Generated aruco_{i}.png")
