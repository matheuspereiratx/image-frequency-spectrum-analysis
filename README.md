# Image frequency spectrum profile for synthetic-image research

A readable starting point for experiments with frequency-domain artefacts in generated images, with no numerical libraries needed.

## Install and run

Needs Python 3.8 or newer and nothing else (Pillow is optional: with it the command line opens any image format, without it PPM files). From the repository folder:

```bash
cd image-frequency-spectrum-analysis
python -m unittest discover -s tests
```

## Usage

```python
from spectrum import spectrum_profile
from spectrum._io import read_image

width, height, pixels = read_image("examples/sample.ppm")
result = spectrum_profile(width, height, pixels)
print(result)
```

Result:

```json
{
  "bands": [
    0.0,
    0.0,
    0.0,
    0.0,
    1.0,
    0.0,
    0.0,
    0.0
  ],
  "hf_ratio": 0.0
}
```

The sample file in `examples/` is a small synthetic fixture generated for the tests, not a real document.

Or from the command line:

```bash
python -m spectrum examples/sample.ppm
```

## API

- `spectrum_profile(width, height, rgba)`

## Under the hood

- Converts to grayscale and shrinks the image to a 32 by 32 grid by averaging cells.
- Computes the 2D discrete Fourier transform separably (rows, then columns) and takes the power at each frequency.
- Groups the power by distance from the centre of the spectrum into 8 radial bands and normalises it to shares of the total, with the DC term left out.
- `hf_ratio` is the share of power beyond half the maximum frequency. Smooth photographs put almost nothing there, and noise and sharp patterns put a lot.

## Before you rely on it

- This is a feature extractor for experiments. It does not decide whether an image is real or generated, and the numbers differ a lot with the camera, the JPEG quality and any resizing.
- 32 by 32 is far too coarse to see the narrow spectral peaks that upsampling leaves. Use a library and the full resolution for real research.
- Treat any single number from it as a hint to investigate, never as a verdict.

## Development

There are no test dependencies. Run `python -m unittest discover -s tests`; the cases are data in `tests/cases.json`, so adding one is a few lines of JSON.

## Beyond this repo

For real deepfake and synthetic image detection, FaceOnLive's deepfake detection SDK is built for the job. A spectrum view like this one is for understanding, not for production decisions.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## License

MIT, see [LICENSE](LICENSE).
