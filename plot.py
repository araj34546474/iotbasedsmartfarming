import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection


def draw_side_3d_view(length, width, height, rooms, ratios):
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    # Define building structure
    vertices = np.array([
        [0, 0, 0], [length, 0, 0], [length, width, 0], [0, width, 0],  # Bottom face
        [0, 0, height], [length, 0, height], [length, width, height], [0, width, height]  # Top face
    ])

    faces = [
        [vertices[j] for j in [0, 1, 2, 3]],  # Bottom
        [vertices[j] for j in [4, 5, 6, 7]],  # Top
        [vertices[j] for j in [0, 1, 5, 4]],  # Front
        [vertices[j] for j in [2, 3, 7, 6]],  # Back
        [vertices[j] for j in [0, 3, 7, 4]],  # Left
        [vertices[j] for j in [1, 2, 6, 5]]  # Right
    ]

    # Draw outer shell of the building
    ax.add_collection3d(Poly3DCollection(faces, facecolors='cyan', linewidths=1, edgecolors='black', alpha=0.3))

    # Calculate room heights based on proportion
    total_units = sum(ratios[room] * rooms[room] for room in rooms)
    unit_height = height / total_units  # Height per unit

    x_offset, z_offset = 0, 0  # Start from bottom left
    room_length = length / 2  # Assuming 2 vertical room stacks
    room_width = width

    room_colors = ['red', 'green', 'blue', 'yellow', 'purple', 'orange']

    for i, (room, count) in enumerate(rooms.items()):
        room_unit = ratios[room]  # Get the relative height ratio
        room_height = unit_height * room_unit

        for _ in range(count):
            x1, x2 = x_offset, x_offset + room_length
            z1, z2 = z_offset, z_offset + room_height
            y1, y2 = 0, room_width

            room_vertices = np.array([
                [x1, y1, z1], [x2, y1, z1], [x2, y2, z1], [x1, y2, z1],  # Bottom face
                [x1, y1, z2], [x2, y1, z2], [x2, y2, z2], [x1, y2, z2]  # Top face
            ])

            room_faces = [
                [room_vertices[j] for j in [0, 1, 2, 3]],  # Bottom
                [room_vertices[j] for j in [4, 5, 6, 7]],  # Top
                [room_vertices[j] for j in [0, 1, 5, 4]],  # Front
                [room_vertices[j] for j in [2, 3, 7, 6]],  # Back
                [room_vertices[j] for j in [0, 3, 7, 4]],  # Left
                [room_vertices[j] for j in [1, 2, 6, 5]]  # Right
            ]

            ax.add_collection3d(Poly3DCollection(room_faces, facecolors=room_colors[i % len(room_colors)], alpha=0.6,
                                                 edgecolors='black'))

            # Label the room in the center
            ax.text((x1 + x2) / 2, width / 2, (z1 + z2) / 2, room, color='black', fontsize=10, ha='center')

            # Move z_offset up for next room (stacking vertically)
            z_offset += room_height
            if z_offset >= height:
                z_offset = 0
                x_offset += room_length  # Start new vertical stack

    # Set limits
    ax.set_xlim([0, length])
    ax.set_ylim([0, width])
    ax.set_zlim([0, height])

    ax.set_xlabel("Length")
    ax.set_ylabel("Width")
    ax.set_zlabel("Height")
    ax.set_title("Side View of 3D Building Layout")

    # **Side 3D View Perspective**
    ax.view_init(elev=20, azim=90)  # Side perspective

    plt.show()


# Get user input
length = float(input("Enter plot length (in meters): "))
width = float(input("Enter plot width (in meters): "))
height = float(input("Enter building height (in meters): "))

num_bedrooms = int(input("Enter number of bedrooms: "))
num_kitchens = int(input("Enter number of kitchens: "))
num_living_rooms = int(input("Enter number of living rooms: "))
num_bathrooms = int(input("Enter number of bathrooms: "))

# Define relative height ratios for each room type
room_ratios = {
    "Bedroom": 1.0,  # Standard size
    "Kitchen": 1.0,  # Almost same as Bedroom
    "Living Room": 1.5,  # Largest room
    "Bathroom": 0.5  # Smallest room
}

# Define room counts
rooms = {
    "Bedroom": num_bedrooms, 
    "Kitchen": num_kitchens,
    "Living Room": num_living_rooms,
    "Bathroom": num_bathrooms
}

# Draw the 3D side view layout
draw_side_3d_view(length, width, height, rooms, room_ratios)