"""Unit definitions and conversions.

A unit maps to its dimension's base unit as ``base = value * factor + offset``.
Temperature is the reason the offset exists: Celsius and Kelvin share a scale but
not an origin, and Fahrenheit shares neither.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Optional


class UnitError(ValueError):
    """Raised for an unknown unit or a conversion across dimensions."""


@dataclass(frozen=True)
class Unit:
    name: str
    dimension: str
    factor: float
    offset: float = 0.0

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("unit name must not be empty")
        if not self.dimension:
            raise ValueError("dimension must not be empty for %s" % self.name)
        if self.factor <= 0:
            raise ValueError("factor must be > 0 for %s" % self.name)


UNITS: Dict[str, Unit] = {
    # temperature, base kelvin
    "C": Unit("C", "temperature", 1.0, 273.15),
    "F": Unit("F", "temperature", 5.0 / 9.0, 255.3722222222222),
    "K": Unit("K", "temperature", 1.0, 0.0),
    # pressure, base pascal
    "Pa": Unit("Pa", "pressure", 1.0),
    "kPa": Unit("kPa", "pressure", 1000.0),
    "hPa": Unit("hPa", "pressure", 100.0),
    "bar": Unit("bar", "pressure", 100000.0),
    "psi": Unit("psi", "pressure", 6894.757293168),
    "atm": Unit("atm", "pressure", 101325.0),
    # length, base metre
    "m": Unit("m", "length", 1.0),
    "cm": Unit("cm", "length", 0.01),
    "mm": Unit("mm", "length", 0.001),
    "in": Unit("in", "length", 0.0254),
    "ft": Unit("ft", "length", 0.3048),
}


def unit(name: str) -> Unit:
    try:
        return UNITS[name]
    except KeyError:
        raise UnitError(
            "unknown unit %r, known: %s" % (name, ", ".join(sorted(UNITS)))
        ) from None


def to_base(value: float, name: str) -> float:
    known = unit(name)
    return float(value) * known.factor + known.offset


def from_base(value: float, name: str) -> float:
    known = unit(name)
    return (float(value) - known.offset) / known.factor


def convert(value: float, source: str, target: str) -> float:
    """Convert between two units of the same dimension."""
    start = unit(source)
    end = unit(target)
    if start.dimension != end.dimension:
        raise UnitError(
            "cannot convert %s to %s: %s vs %s"
            % (source, target, start.dimension, end.dimension)
        )
    return from_base(to_base(value, source), target)


def scale_raw(raw: float, scale: float, offset: float = 0.0) -> float:
    """Turn a raw count into an engineering value: ``raw * scale + offset``."""
    if scale == 0:
        raise ValueError("scale must not be zero")
    return float(raw) * float(scale) + float(offset)


def clamp(
    value: float, low: Optional[float] = None, high: Optional[float] = None
) -> float:
    """Limit a value to a range. Either end may be omitted."""
    result = float(value)
    if low is not None and high is not None and low > high:
        raise ValueError("low must not be above high")
    if low is not None and result < low:
        result = float(low)
    if high is not None and result > high:
        result = float(high)
    return result
