import math
import matplotlib.pyplot as plt


def koch_curve(x1, y1, x2, y2, level, points):
    """Build one side of the Koch curve."""
    if level == 0:
        points.append((x1, y1))
        return

    dx = x2 - x1
    dy = y2 - y1

    x_a = x1 + dx / 3
    y_a = y1 + dy / 3
    x_b = x1 + 2 * dx / 3
    y_b = y1 + 2 * dy / 3

    angle = math.radians(60)
    x_c = x_a + (x_b - x_a) * math.cos(angle) - (y_b - y_a) * math.sin(angle)
    y_c = y_a + (x_b - x_a) * math.sin(angle) + (y_b - y_a) * math.cos(angle)

    koch_curve(x1, y1, x_a, y_a, level - 1, points)
    koch_curve(x_a, y_a, x_c, y_c, level - 1, points)
    koch_curve(x_c, y_c, x_b, y_b, level - 1, points)
    koch_curve(x_b, y_b, x2, y2, level - 1, points)


def draw_koch_snowflake(level):
    """Draw a Koch snowflake."""
    height = math.sqrt(3) / 2
    vertices = [(0, 0), (1, 0), (0.5, height), (0, 0)]
    points = []

    for i in range(3):
        x1, y1 = vertices[i]
        x2, y2 = vertices[i + 1]
        koch_curve(x1, y1, x2, y2, level, points)
    points.append(vertices[0])

    x_values, y_values = zip(*points)
    plt.figure(figsize=(8, 8))
    plt.plot(x_values, y_values)
    plt.axis("equal")
    plt.axis("off")
    plt.title(f"Koch snowflake, level {level}")
    plt.show()


def main():
    level = int(input("Enter recursion level: "))
    draw_koch_snowflake(level)


if __name__ == "__main__":
    main()
