from typing import Tuple, List

from collections import namedtuple

import numpy as np

import namedtuples as nt


def create(points: Tuple, n) -> List:

    # separate points into variables
    p1, p2, p3 = points

    # create lines between points
    l1 = nt.Line(p1.x, p3.x, p1.y, p3.y)
    l2 = nt.Line(p3.x, p2.x, p3.y, p2.y)

    lines = []

    # vertical and horizontal distances between points
    l1_dists = nt.HVdist(l1.x2 - l1.x1, l1.y1 - l1.y2)
    l2_dists = nt.HVdist(l2.x2 - l2.x1, l2.y1 - l2.y2)

    # distances between intermediate points
    l1_im_dists = nt.HVdist(l1_dists.x / n, l1_dists.y / n)
    l2_im_dists = nt.HVdist(l2_dists.x / n, l2_dists.y / n)

    for i in range(0, n+1):

        l = nt.Line(l1.x1 + (l1_im_dists.x * i), 
                    l2.x1 + (l2_im_dists.x * i),
                    l1.y1 - (l1_im_dists.y * i),
                    l2.y1 - (l2_im_dists.y * i))

        lines.append(l)

    return lines