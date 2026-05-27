import typing

Point = typing.NamedTuple("Point", [('x', int), ('y', int)])

Line = typing.NamedTuple("Line", [('x1', float), ('x2', float), ('y1', float), ('y2', float)])

HVdist = typing.NamedTuple("HVdist", [('x', float), ('y', float)])