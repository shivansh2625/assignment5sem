import matplotlib.pyplot as plt

# Function to implement DDA Line Drawing Algorithm
def dda_line(x0, y0, x1, y1):
    # Step 1: Calculate dx and dy
    dx = x1 - x0
    dy = y1 - y0

    # Step 2: Find the number of steps (maximum of dx or dy)
    steps = max(abs(dx), abs(dy))

    # Step 3: Calculate increment for each step
    x_increment = dx / steps
    y_increment = dy / steps

    # Step 4: Initialize starting point
    x = x0
    y = y0

    # Lists to store all points
    x_points = []
    y_points = []

    # Step 5: Generate all intermediate points
    for _ in range(int(steps) + 1):
        x_points.append(round(x))  # Round to nearest integer
        y_points.append(round(y))
        x += x_increment
        y += y_increment

    return x_points, y_points


# Example usage
if __name__ == "__main__":
    # Define starting and ending coordinates
    x0, y0 = 10, 20
    x1, y1 = 200, 150

    # Get line points using DDA algorithm
    x_vals, y_vals = dda_line(x0, y0, x1, y1)

    # Plot the line using matplotlib
    plt.figure(figsize=(8, 6))
    plt.plot(x_vals, y_vals, marker='o', color='blue', linestyle='-', linewidth=1, markersize=4)
    plt.title('DDA Line Drawing Algorithm')
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.grid(True)
    plt.axis('equal')
    plt.show()