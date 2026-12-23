"""Unit conversion for sensor readings.

Every unit is defined by how it maps to its dimension's base unit: one factor and
one offset. That is enough for Celsius and Fahrenheit as well as for kPa and psi,
and it keeps the arithmetic in one place.

The other half of the package is the step before conversion: turning raw ADC
counts into an engineering value with a scale and an offset, and clamping the
result so a saturated channel does not report a plausible-looking number.

Pure Python, no dependencies.
"""

from .convert import (
    UNITS,
    Unit,
    UnitError,
    clamp,
    convert,
    from_base,
    scale_raw,
    to_base,
    unit,
)

__all__ = [
    "Unit",
    "UNITS",
    "UnitError",
    "unit",
    "convert",
    "to_base",
    "from_base",
    "scale_raw",
    "clamp",
]

__version__ = "0.1.0"
