"""Calculatrice en ligne de commande : calc add 2 3 -> 5."""
import argparse
import operator


def number(text):
    try:
        return int(text)
    except ValueError:
        return float(text)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="calc")
    sub = parser.add_subparsers(dest="op", required=True)
    for name, func in (("add", operator.add), ("sub", operator.sub)):
        p = sub.add_parser(name)
        p.add_argument("a", type=number)
        p.add_argument("b", type=number)
        p.set_defaults(func=func)
    args = parser.parse_args(argv)
    print(args.func(args.a, args.b))
