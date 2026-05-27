import namedtuples as nt
import bccalc
import bcplot


def main():

    # p1 = nt.Point(0.5,7)
    # p2 = nt.Point(5.5,3)
    # p3 = nt.Point(2,1)
    p1 = nt.Point(10.0, 90.0)
    p2 = nt.Point(20.0, 10.0)
    p3 = nt.Point(70.0 ,30.0)

    bc = bccalc.create((p1,p2,p3), 16)

    bcplot.plotlines(bc, "#0000C0")


if __name__ == "__main__":

    main()