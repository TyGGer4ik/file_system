import argparse
import os


def get_file_tree(path):
    file_tree = []
    for name in os.listdir(path):
        full_path = os.path.join(path, name)
        if os.path.isdir(full_path):
            file_tree.append((name, get_file_tree(full_path)))
        else:
            file_tree.append(name)
    return file_tree


def print_file_tree(file_tree, prefix="", folders_only=False, include=None, exclude=None, max_depth=None, pretty=False, depth=0):
    if max_depth is not None and depth >= max_depth:
        return

    visible = []
    for element in file_tree:
        name = element[0] if type(element) is tuple else element
        if type(element) is not tuple and folders_only:
            continue
        if (include is None or include in name) and (exclude is None or exclude not in name):
            visible.append(element)

    for i, element in enumerate(visible):
        last = i == len(visible) - 1
        if pretty:
            branch = "└── " if last else "├── "
            next_prefix = prefix + ("    " if last else "│   ")
        else:
            branch = ""
            next_prefix = prefix + "   "

        if type(element) is tuple:
            name, sub_tree = element
            print(prefix + branch + name)
            print_file_tree(sub_tree, next_prefix, folders_only, include, exclude, max_depth, pretty, depth + 1)
        else:
            print(prefix + branch + element)


parser = argparse.ArgumentParser(
    description = 'Show the file tree'
)

parser.add_argument("path", 
    help="Path to the directory"
)

parser.add_argument(
    "--folders-only",
    action="store_true",
    help="Don't show files in the file tree",
)

parser.add_argument(
    "--include",
    metavar="SOME_TEXT",
    help="Show elements with substring 'SOME TEXT'",
)

parser.add_argument(
    "--exclude",
    metavar="SOME_TEXT",
    help="Don't show elements with substring 'SOME TEXT'",
)

parser.add_argument(
    "--max-depth",
    type=int,
    metavar="tree_depth",
    help="Limit the depth of the file tree to 'tree_depth' levels",
)

parser.add_argument(
    "--pretty",
    action="store_true",
    help="Show the file tree in a pretty format"
)

args = parser.parse_args()
if not os.path.exists(args.path) or not os.path.isdir(args.path):
    print(f"Path '{args.path}' does not exist or is not a directory")
else:
    print(f"{args.path}")
    print_file_tree(
        get_file_tree(args.path),
        folders_only=args.folders_only,
        include=args.include,
        exclude=args.exclude,
        max_depth=args.max_depth,
        pretty=args.pretty,
    )