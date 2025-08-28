"""Radial power-spectrum profile of a 32x32 grayscale reduction of an image (plain DFT)."""
import math

__all__ = ["spectrum_profile"]

_N = 32
_BANDS = 8


def _reduce(width, height, rgba):
    out = []
    for cy in range(_N):
        y0 = cy * height // _N
        y1 = max(y0 + 1, (cy + 1) * height // _N)
        for cx in range(_N):
            x0 = cx * width // _N
            x1 = max(x0 + 1, (cx + 1) * width // _N)
            total = count = 0
            for y in range(y0, y1):
                for x in range(x0, x1):
                    i = (y * width + x) * 4
                    total += (299 * rgba[i] + 587 * rgba[i + 1] + 114 * rgba[i + 2]) // 1000
                    count += 1
            out.append(total / count)
    return out


def spectrum_profile(width, height, rgba):
    g = _reduce(width, height, rgba)
    cos = [[math.cos(2 * math.pi * k * n / _N) for n in range(_N)] for k in range(_N)]
    sin = [[math.sin(2 * math.pi * k * n / _N) for n in range(_N)] for k in range(_N)]
    rows = []
    for y in range(_N):
        re, im = [0.0] * _N, [0.0] * _N
        for k in range(_N):
            for n in range(_N):
                v = g[y * _N + n]
                re[k] += v * cos[k][n]
                im[k] -= v * sin[k][n]
        rows.append((re, im))
    power = [[0.0] * _N for _ in range(_N)]
    for u in range(_N):
        for k in range(_N):
            re = im = 0.0
            for y in range(_N):
                a, b = rows[y][0][u], rows[y][1][u]
                c, s = cos[k][y], -sin[k][y]
                re += a * c - b * s
                im += a * s + b * c
            power[k][u] = re * re + im * im
    bands = [0.0] * _BANDS
    total = hf = 0.0
    for v in range(_N):
        fy = min(v, _N - v)
        for u in range(_N):
            fx = min(u, _N - u)
            r = math.sqrt(fx * fx + fy * fy)
            if r == 0:
                continue
            p = power[v][u]
            bands[min(_BANDS - 1, int(r / 2))] += p
            total += p
            if r > 8:
                hf += p
    if total <= power[0][0] * 1e-12:
        return {"bands": [0.0] * _BANDS, "hf_ratio": 0.0}
    r6 = lambda x: round(x, 6)
    return {"bands": [r6(b / total) for b in bands], "hf_ratio": r6(hf / total)}
