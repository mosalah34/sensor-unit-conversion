import pytest

from units import UNITS, Unit, UnitError, clamp, convert, from_base, scale_raw, to_base, unit


def test_unit_lookup_and_unknown_names():
    assert unit("kPa").dimension == "pressure"
    with pytest.raises(UnitError) as info:
        unit("furlong")
    assert "kPa" in str(info.value)


def test_celsius_to_fahrenheit():
    assert convert(0, "C", "F") == pytest.approx(32.0)
    assert convert(100, "C", "F") == pytest.approx(212.0)
    assert convert(-40, "C", "F") == pytest.approx(-40.0)


def test_fahrenheit_to_celsius():
    assert convert(32, "F", "C") == pytest.approx(0.0)
    assert convert(212, "F", "C") == pytest.approx(100.0)


def test_kelvin_round_trip():
    assert convert(0, "C", "K") == pytest.approx(273.15)
    assert convert(273.15, "K", "C") == pytest.approx(0.0)
    assert convert(300, "K", "F") == pytest.approx(80.33, abs=1e-2)


def test_pressure_conversions():
    assert convert(1, "bar", "kPa") == pytest.approx(100.0)
    assert convert(1013.25, "hPa", "kPa") == pytest.approx(101.325)
    assert convert(1, "atm", "Pa") == pytest.approx(101325.0)
    assert convert(1, "psi", "Pa") == pytest.approx(6894.757, abs=1e-3)


def test_length_conversions():
    assert convert(1, "in", "mm") == pytest.approx(25.4)
    assert convert(1, "ft", "m") == pytest.approx(0.3048)
    assert convert(100, "cm", "m") == pytest.approx(1.0)


def test_a_same_unit_conversion_is_the_identity():
    for name in UNITS:
        assert convert(12.5, name, name) == pytest.approx(12.5)


def test_converting_across_dimensions_is_refused():
    with pytest.raises(UnitError) as info:
        convert(1, "C", "kPa")
    assert "temperature" in str(info.value)


def test_base_round_trip():
    for name in UNITS:
        value = 7.5
        assert from_base(to_base(value, name), name) == pytest.approx(value)


def test_scale_raw_applies_scale_and_offset():
    assert scale_raw(0, 0.01, -40.0) == pytest.approx(-40.0)
    assert scale_raw(4095, 0.01, -40.0) == pytest.approx(0.95)
    assert scale_raw(100, 2.0) == pytest.approx(200.0)
    with pytest.raises(ValueError):
        scale_raw(1, 0.0)


def test_clamp_limits_both_ends():
    assert clamp(5, 0, 10) == 5
    assert clamp(-3, 0, 10) == 0
    assert clamp(99, 0, 10) == 10
    assert clamp(-3, None, 10) == -3
    assert clamp(99, 0, None) == 99
    assert clamp(5) == 5


def test_clamp_rejects_an_inverted_range():
    with pytest.raises(ValueError):
        clamp(1, 10, 0)


def test_unit_validation():
    with pytest.raises(ValueError):
        Unit("", "temperature", 1.0)
    with pytest.raises(ValueError):
        Unit("X", "", 1.0)
    with pytest.raises(ValueError):
        Unit("X", "temperature", 0.0)
