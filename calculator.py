import argparse


def calc(a, b, action):
    if action == '+':
        return a + b
    if action == '-':
        return a - b
    if action == '*':
        return a * b
    if action == '/':
        if b == 0:
            return 'ZeroDivision'
        return a / b


parser = argparse.ArgumentParser(
    description = 'Calculator'
)

parser.add_argument(
    "first",
    type=float,
    help="First number",
)
parser.add_argument(
    "second",
    type=float,
    help="Second number",
)

parser.add_argument(
    "-a",
    "--action",
    required=True,
    choices=["+", "-", "*", "/"],
    help="Operation (+, -, *, /)",
)

parser.add_argument(
    "-v",
    "--verbose",
    action="store_true",
    help="output: first *action* second = result",
)

args = parser.parse_args()

if calc(args.first, args.second, args.action) == "ZeroDivision":
        print("ZeroDivision")
elif args.verbose:
    print(f"{args.first:g}" + ' ' + args.action + ' ' + f"{args.second:g}" + ' = ' + f"{calc(args.first, args.second, args.action):g}")
else:
    print(f"{calc(args.first, args.second, args.action):g}")
