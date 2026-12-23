# sensor-unit-conversion

Temperature, pressure and length conversion, plus raw-count scaling, in pure Python.

Two things happen between a sensor and a number a person reads. First the raw
counts become an engineering value, with a scale and an offset from the
datasheet. Then that value may have to be shown in another unit. Both steps are
small, both are easy to get subtly wrong, and both are here in one place.

No dependencies, Python 3.8+.

## What is in the box

| Module | Purpose |
| --- | --- |
| `units/convert.py` | `Unit`, `UNITS`, `unit`, `convert`, `to_base`, `from_base`, `scale_raw`, `clamp` |

## Quick start

```python
from units import clamp, convert, scale_raw

print(convert(100, "C", "F"))        # 212.0
print(convert(1013.25, "hPa", "kPa"))  # 101.325
print(convert(1, "in", "mm"))        # 25.4

print(scale_raw(4095, 0.05, -40.0))  # 164.75
print(clamp(164.75, -40.0, 85.0))    # 85.0
```

## How a unit is defined

Every unit maps to its dimension's base unit with one line:

```
base = value * factor + offset
```

- Temperature uses Kelvin as the base, which is why Celsius and Fahrenheit need
  the offset as well as the factor.
- Pressure uses the pascal, length the metre.
- Converting across dimensions is refused with an error naming both dimensions,
  so a Celsius-to-kPa mistake fails where it is written.

`scale_raw` and `clamp` are the other half: a raw count times a scale plus an
offset gives the engineering value, and clamping keeps a saturated channel from
reporting a plausible-looking number outside the part's range.

Units included: `C`, `F`, `K`; `Pa`, `kPa`, `hPa`, `bar`, `psi`, `atm`; `m`, `cm`,
`mm`, `in`, `ft`.

## Example output

`python examples/demo.py`:

```
Temperature
      C        F        K
  -40.00  -40.00  233.15
    0.00   32.00  273.15
   25.00   77.00  298.15
  100.00  212.00  373.15

Pressure
      kPa       hPa       psi
    95.000    950.00    13.779
   101.325   1013.25    14.696
   110.000   1100.00    15.954

Raw ADC counts to temperature
  raw * 0.05 -40.0, clamped to -40.0..85.0
     raw    scaled   clamped
       0   -40.00   -40.00
    1000    10.00    10.00
    2048    62.40    62.40
    4095   164.75    85.00

Length
  25 mm = 0.9843 in
  1 ft  = 304.8 mm
```

The values are examples, not measurements from a particular part. The run is
deterministic: no clock, no randomness.

## Tests

```
python -m pytest -q
```

The suite covers unit lookup and unknown names, Celsius/Fahrenheit/Kelvin
conversions in both directions, pressure and length conversions, the identity
case for every unit, refusing a cross-dimension conversion, the base round trip,
`scale_raw` with and without an offset, clamping at both ends and with an omitted
bound, and the validation on `Unit`.

## Notes and limits

- Floating point throughout, so the results carry the usual binary rounding. A
  value that should land on exactly 32.0 prints as 32.0 here, but a chain of
  conversions can drift in the last bits.
- No compound units (m/s, kg/m3), no decibels, no time units, no angles. Adding
  them is a `Unit` entry only if the dimension has a single base unit.
- The conversion table is fixed in the module. There is no registry API for adding
  units at runtime, which keeps the set of possible mistakes small.
- Nothing here has been checked against a sensor datasheet; the raw scaling in the
  demo is an example, and the clamp limits are made up.

## Layout

```
units/               package
tests/               pytest suite
examples/demo.py     the run above
```
