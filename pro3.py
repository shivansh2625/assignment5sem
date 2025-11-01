import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    """
    Bresenham's Line Drawing Algorithm
    Returns a list of pixel coordinates (x, y) that form the line.
    """

    points = []  # store the line pixels

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1  # step in x
    sy = 1 if y1 < y2 else -1  # step in y

    err = dx - dy  # decision parameter

    while True:
        points.append((x1, y1))  # plot the current point

        if x1 == x2 and y1 == y2:  # line complete
            break

        e2 = 2 * err
        if e2 > -dy:   # move in x direction
            err -= dy
            x1 += sx
        if e2 < dx:    # move in y direction
            err += dx
            y1 += sy

    return points


# Example usage
if __name__ == "__main__":
    x1, y1 = 2, 2
    x2, y2 = 15, 10

    line_points = bresenham_line(x1, y1, x2, y2)

    # Plotting
    xs, ys = zip(*line_points)
    plt.figure(figsize=(6, 6))
    plt.plot(xs, ys, 'ro')  # red dots for pixels
    plt.title("Bresenham's Line Drawing Algorithm")
    plt.grid(True)
    plt.show()