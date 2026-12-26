import os


class Counts(dict):
    """Count token -> int, parsed once per distinct token and cached."""

    def __missing__(self, token):
        value = int(token)
        self[token] = value
        return value


in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(in_dir)[0]
fd = os.open(in_dir + "/" + name, os.O_RDONLY)
data = os.read(fd, 800001)
os.close(fd)

if len(data) < 16384:
    # Small line: split letters and counts apart in bytes, repeat, join.
    letters = data.translate(bytes.maketrans(b"0123456789\n", b" " * 11)).split()
    counts = map(int, data.translate(
        bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\n", b" " * 27)).split())
    result = b"".join(map(bytes.__mul__, letters, counts)) + b"\n"
else:
    # Large line: work in str, where translate can delete the digits to
    # pack the letters and blank the letters to split out the counts.
    # Repeat and join in chunks of 4096 pairs for cache locality.
    delete_digits = [chr(c) for c in range(256)]
    for c in b"0123456789\n":
        delete_digits[c] = None
    blank_letters = [chr(c) for c in range(256)]
    for c in range(97, 123):
        blank_letters[c] = " "
    blank_letters[10] = " "

    text = data.decode("latin1")
    letters = text.translate(delete_digits)
    count_tokens = text.translate(blank_letters).split()
    get_count = Counts().__getitem__
    mul = str.__mul__
    pieces = []
    append = pieces.append
    for start in range(0, len(letters), 4096):
        stop = start + 4096
        counts = map(get_count, count_tokens[start:stop])
        append("".join(map(mul, letters[start:stop], counts)))
    append("\n")
    result = "".join(pieces).encode("latin1")

fd = os.open(out_dir + "/" + name[:-2] + "out",
             os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
view = memoryview(result)
while view:
    view = view[os.write(fd, view):]
os.close(fd)
