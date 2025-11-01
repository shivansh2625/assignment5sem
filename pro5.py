import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.animation as animation

# Function to draw the car at a given position
def draw_car(ax, x, y):
    # Car body (rectangle)
    body = patches.Rectangle((x, y), 2, 1, facecolor="skyblue", edgecolor="black")
    ax.add_patch(body)

    # Car roof (smaller rectangle)
    roof = patches.Rectangle((x+0.5, y+1), 1, 0.5, facecolor="blue", edgecolor="black")
    ax.add_patch(roof)

    # Wheels (circles)
    wheel1 = patches.Circle((x+0.5, y-0.2), 0.2, facecolor="black")
    wheel2 = patches.Circle((x+1.5, y-0.2), 0.2, facecolor="black")
    ax.add_patch(wheel1)
    ax.add_patch(wheel2)

# Animation function
def animate(i):
    ax.clear()
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 5)
    ax.set_aspect('equal')
    draw_car(ax, i*0.2, 2)  # Translation along x-axis

# Setup figure
fig, ax = plt.subplots()
ani = animation.FuncAnimation(fig, animate, frames=100, interval=50, repeat=True)

plt.show()