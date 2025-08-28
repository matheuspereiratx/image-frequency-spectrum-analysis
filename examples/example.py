import pathlib
import sys

# lets `python examples/example.py` run from a fresh clone, no install needed
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from spectrum import spectrum_profile
from spectrum._io import read_image

width, height, pixels = read_image("examples/sample.ppm")
result = spectrum_profile(width, height, pixels)
print(result)
