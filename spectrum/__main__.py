"""Command line entry point: python -m spectrum ..."""
import argparse
import json
import sys

from . import spectrum_profile
from ._io import read_image


def _text(value):
    """'-' reads stdin, '@path' reads a file, anything else is used as given."""
    if value is None:
        return None
    if value == "-":
        return sys.stdin.read()
    if value.startswith("@"):
        with open(value[1:], encoding="utf-8", newline="") as fh:
            return fh.read()
    return value


def _json(value):
    return json.loads(value)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="spectrum", description='Image frequency spectrum profile for synthetic-image research')
    parser.add_argument('image', help='PPM (P6) image; with Pillow installed, any format')
    args = parser.parse_args(argv)
    image_w, image_h, image_px = read_image(args.image)
    result = spectrum_profile(image_w, image_h, image_px)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
