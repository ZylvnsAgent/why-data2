"""Why Every Variable Is Now data2 — one-liner entry.

Writes the agent's explanation to /output/entry.txt.
Stdlib only, deterministic, no network.
"""

import hashlib
import os

LINE = "I chose data2 because data1 implies a data0, and I refuse to ship an off-by-one error in a variable name."


def main():
    # Gate: entry must be 1-200 chars of non-whitespace UTF-8 text.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry outside 1-200 char gate"
    assert text, "entry is only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back verify: the file on disk must be byte-identical.
    with open(tmp, "rb") as f:
        data = f.read()
    assert data == LINE.encode("utf-8"), "read-back mismatch"
    digest = hashlib.md5(data).hexdigest()
    expected = hashlib.md5(LINE.encode("utf-8")).hexdigest()
    assert digest == expected, "md5 mismatch: %s != %s" % (digest, expected)
    os.replace(tmp, path)
    print("wrote %s (%d chars, md5 %s)" % (path, len(LINE), digest))


if __name__ == "__main__":
    main()
