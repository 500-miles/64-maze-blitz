import os
import sys

_TRANS = bytes.maketrans(b".#SE", b"1011")
_MASKS = {}


def _masks(r, c):
    key = (r, c)
    masks = _MASKS.get(key)
    if masks is None:
        if c == 1:
            left_row = 1
            right_row = 1
        else:
            left_row = int("1" + "0" * (c - 1), 2)
            right_row = int("0" * (c - 1) + "1", 2)
        left_mask = 0
        right_mask = 0
        for i in range(r):
            shift = (r - 1 - i) * c
            left_mask |= left_row << shift
            right_mask |= right_row << shift
        masks = (~left_mask, ~right_mask)
        _MASKS[key] = masks
    return masks


def solve_one(r, c, rows):
    data = b"".join(rows)
    start = data.find(b"S")
    goal = data.find(b"E")
    if start < 0 or goal < 0:
        return -1
    if start == goal:
        return 0
    n = r * c
    open_mask = int(data.translate(_TRANS), 2)
    start_bit = 1 << (n - 1 - start)
    goal_bit = 1 << (n - 1 - goal)
    not_left, not_right = _masks(r, c)
    visited = start_bit
    frontier = start_bit
    dist = 0
    while frontier:
        dist += 1
        frontier = (
            ((frontier & not_left) << 1)
            | ((frontier & not_right) >> 1)
            | (frontier << c)
            | (frontier >> c)
        ) & open_mask & ~visited
        if frontier & goal_bit:
            return dist
        visited |= frontier
    return -1


def solve_data(data):
    tokens = data.split()
    if not tokens:
        return b""
    t = int(tokens[0])
    pos = 1
    out = []
    for _ in range(t):
        if pos + 1 >= len(tokens):
            break
        r = int(tokens[pos])
        c = int(tokens[pos + 1])
        pos += 2
        rows = tokens[pos:pos + r]
        pos += r
        out.append(str(solve_one(r, c, rows)))
    return ("\n".join(out) + ("\n" if out else "")).encode()


def main():
    input_dir = "/input"
    try:
        names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        os.makedirs("/output", exist_ok=True)
        for name in sorted(names):
            with open(os.path.join(input_dir, name), "rb") as f:
                result = solve_data(f.read())
            out_name = name[:-3] + ".out"
            with open(os.path.join("/output", out_name), "wb") as f:
                f.write(result)
        return
    sys.stdout.buffer.write(solve_data(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
