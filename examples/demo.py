"""Convert a few sensor readings and scale raw ADC counts.

The values are examples, not measurements from a particular part.

Run with:  python examples/demo.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from units import clamp, convert, scale_raw

TEMPERATURES_C = [-40.0, 0.0, 25.0, 100.0]
PRESSURES_KPA = [95.0, 101.325, 110.0]
RAW_COUNTS = [0, 1000, 2048, 4095]
RAW_SCALE = 0.05
RAW_OFFSET = -40.0
SENSOR_LOW = -40.0
SENSOR_HIGH = 85.0


def main():
    print("Temperature")
    print("      C        F        K")
    for celsius in TEMPERATURES_C:
        print(
            "  %6.2f  %6.2f  %6.2f"
            % (
                celsius,
                convert(celsius, "C", "F"),
                convert(celsius, "C", "K"),
            )
        )
    print()

    print("Pressure")
    print("      kPa       hPa       psi")
    for kpa in PRESSURES_KPA:
        print(
            "  %8.3f  %8.2f  %8.3f"
            % (kpa, convert(kpa, "kPa", "hPa"), convert(kpa, "kPa", "psi"))
        )
    print()

    print("Raw ADC counts to temperature")
    print("  raw * %.2f %+.1f, clamped to %.1f..%.1f" % (RAW_SCALE, RAW_OFFSET, SENSOR_LOW, SENSOR_HIGH))
    print("     raw    scaled   clamped")
    for raw in RAW_COUNTS:
        scaled = scale_raw(raw, RAW_SCALE, RAW_OFFSET)
        print("  %6d  %7.2f  %7.2f" % (raw, scaled, clamp(scaled, SENSOR_LOW, SENSOR_HIGH)))
    print()

    print("Length")
    print("  25 mm = %.4f in" % convert(25, "mm", "in"))
    print("  1 ft  = %.1f mm" % convert(1, "ft", "mm"))


if __name__ == "__main__":
    main()
