#!/usr/bin/env python3
"""Check that every link, image, script and style sheet of a built site leads to something in it.

    tools/check_links.py DIRECTORY BASE_URL

DIRECTORY is what was built to be served at BASE_URL. An address on another host is not followed. It lists
what is broken, with a page that has it, and exits with 1 if anything is.
"""

import pathlib, sys

# sysl takes a directory named `__pycache__` for one of its own, and builds nothing while it is there.
sys.dont_write_bytecode = True

from compare import check_links


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)

    root = pathlib.Path(sys.argv[1])
    if not (root / "index.html").is_file():
        sys.exit(f"check_links: there is no site in {root}")

    sys.exit(1 if check_links(root, sys.argv[2].rstrip("/") + "/", 200) else 0)


if __name__ == "__main__":
    main()
