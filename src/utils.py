def pretty_print(grid):
    for row in grid:
        print("\t".join(str(x) if x != 0 else "." for x in row))
    print()