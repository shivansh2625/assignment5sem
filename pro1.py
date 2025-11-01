import numpy as np
import matplotlib.pyplot as plt

# Function to apply translation
def translate(points, tx, ty):
    # Add translation values to x and y coordinates
    translation_matrix = np.array([tx, ty])
    return points + translation_matrix

# Function to apply rotation
def rotate(points, angle_degrees):
    # Convert angle to radians
    angle = np.radians(angle_degrees)
    # Rotation matrix
    rotation_matrix = np.array([[np.cos(angle), -np.sin(angle)],
                                [np.sin(angle),  np.cos(angle)]])
    return points.dot(rotation_matrix.T)

# Function to apply scaling
def scale(points, sx, sy):
    # Scaling matrix
    scaling_matrix = np.array([[sx, 0],
                               [0, sy]])
    return points.dot(scaling_matrix.T)

# ---------------- MAIN PROGRAM ---------------- #

# Define a 2D object (triangle with 3 points)
triangle = np.array([[0, 0],
                     [1, 0],
                     [0.5, 1],
                     [0, 0]])  # closed shape (repeat first point)

# Plot original object
plt.figure(figsize=(8, 8))
plt.plot(triangle[:, 0], triangle[:, 1], 'b-o', label="Original")

# Apply Translation
translated = translate(triangle, tx=2, ty=1)
plt.plot(translated[:, 0], translated[:, 1], 'g-o', label="Translated")

# Apply Rotation (around origin)
rotated = rotate(triangle, angle_degrees=45)
plt.plot(rotated[:, 0], rotated[:, 1], 'r-o', label="Rotated 45°")

# Apply Scaling
scaled = scale(triangle, sx=2, sy=0.5)
plt.plot(scaled[:, 0], scaled[:, 1], 'm-o', label="Scaled (x2, y0.5)")

# Formatting the plot
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.legend()
plt.title("2D Transformations: Translation, Rotation, Scaling")
plt.grid(True)
plt.axis("equal")
plt.show()