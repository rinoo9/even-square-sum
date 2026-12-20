"""Sum the squares of the even integers on one line.

The grader drops each test line in /input/<id>.in and reads the
answer from /output/<id>.out, so this program works file to file
and never touches standard input or output in that setting.
"""

import os


EVEN_LAST_DIGITS = b"02468"


def even_square_sum(data):
    total = 0
    for token in data.split():
        # Parity lives in the last digit, sign included or not, so
        # odd values never need converting at all. That keeps the
        # huge odd integers in the tests cheap to skip.
        if token[-1:] in EVEN_LAST_DIGITS:
            value = int(token)
            total += value * value
    return total


def solve_file(source_path, answer_path):
    with open(source_path, "rb") as handle:
        data = handle.read()
    answer = even_square_sum(data)
    folder = os.path.dirname(answer_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(answer_path, "w", encoding="ascii") as handle:
        handle.write(str(answer))
        handle.write("\n")


def main():
    input_dir = "/input"
    output_dir = "/output"
    names = []
    if os.path.isdir(input_dir):
        names = sorted(name for name in os.listdir(input_dir)
                       if name.endswith(".in"))
    if names:
        for name in names:
            stem = name[:-3]
            solve_file(os.path.join(input_dir, name),
                       os.path.join(output_dir, stem + ".out"))
        return
    # Local fallback only: no grader files, so read stdin instead.
    import sys
    data = sys.stdin.buffer.read()
    sys.stdout.write(str(even_square_sum(data)) + "\n")


if __name__ == "__main__":
    main()
