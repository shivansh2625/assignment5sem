import matplotlib.pyplot as plt

# DDA Line Drawing Algorithm
def dda_line(x1, y1, x2, y2):
    points = []
    dx = x2 - x1
    dy = y2 - y1

    steps = int(max(abs(dx), abs(dy)))
    x_inc = dx / steps
    y_inc = dy / steps

    x, y = x1, y1
    for _ in range(steps + 1):
        points.append((round(x), round(y)))
        x += x_inc
        y += y_inc
    return points

# Draw polygon using DDA
def draw_polygon(vertices):
    all_points = []
    n = len(vertices)
    for i in range(n):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % n]  # connect last to first
        all_points.extend(dda_line(x1, y1, x2, y2))
    return all_points

# Example usage
if __name__ == "__main__":
    # Define polygon vertices (pentagon example)
    vertices = [(2, 1), (8, 2), (7, 6), (4, 8), (1, 5)]

    # Get all line points
    polygon_points = draw_polygon(vertices)

    # Plot using matplotlib
    xs, ys = zip(*polygon_points)
    plt.scatter(xs, ys, c="blue", s=10)  # draw pixels
    plt.gca().set_aspect('equal', adjustable='box')
    plt.title("Polygon using DDA Line Drawing Algorithm")
    plt.show()