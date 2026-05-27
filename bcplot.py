from typing import Tuple

import matplotlib.pyplot as plt


def plotlines(lines: Tuple, color: str) -> None:

    for line in lines:

        plt.plot([line.x1, line.x2],
                 [line.y1, line.y2],
                 linestyle="-",
                 linewidth=0.5,
                 marker=".",
                 color=color)

    plt.xlabel("X")
    plt.ylabel("Y")

    plt.gca().set_aspect('equal')
    plt.title("Bezier Curve")
    plt.grid(True)

    plt.show()