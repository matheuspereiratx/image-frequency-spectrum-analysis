"""Image loading for the command line and the examples. Uses Pillow when it is installed, otherwise reads PPM (P6)."""


def _read_ppm(path):
    with open(path, "rb") as fh:
        data = fh.read()
    tokens, pos = [], 0
    while len(tokens) < 4:
        while data[pos:pos + 1].isspace():
            pos += 1
        if data[pos:pos + 1] == b"#":
            while data[pos:pos + 1] not in (b"\n", b""):
                pos += 1
            continue
        start = pos
        while pos < len(data) and not data[pos:pos + 1].isspace():
            pos += 1
        tokens.append(data[start:pos])
    pos += 1
    if tokens[0] != b"P6" or int(tokens[3]) != 255:
        raise ValueError("only 8-bit binary PPM (P6) files can be read without Pillow; install Pillow for other formats")
    width, height = int(tokens[1]), int(tokens[2])
    rgb = data[pos:pos + width * height * 3]
    out = bytearray(width * height * 4)
    out[0::4], out[1::4], out[2::4], out[3::4] = rgb[0::3], rgb[1::3], rgb[2::3], b"\xff" * (width * height)
    return width, height, bytes(out)


def read_image(path):
    """Return (width, height, rgba_bytes)."""
    try:
        from PIL import Image
    except ImportError:
        return _read_ppm(path)
    image = Image.open(path).convert("RGBA")
    return image.width, image.height, image.tobytes()
