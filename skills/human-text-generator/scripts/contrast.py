"""Check an opaque sRGB text pair. Exit 0 meets the threshold, 1 misses it, 2 invalid input."""
import argparse
import re


def luminance(value):
    if not re.fullmatch(r"#?[a-fA-F0-9]{6}", value):
        raise argparse.ArgumentTypeError("Use #RRGGBB for opaque sRGB colors")
    rgb = bytes.fromhex(value.lstrip("#"))
    def linear(channel):
        c = channel / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return sum(linear(c) * w for c, w in zip(rgb, (0.2126, 0.7152, 0.0722)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("foreground", type=luminance)
    parser.add_argument("background", type=luminance)
    parser.add_argument("--large", action="store_true", help="Only for qualifying large text")
    args = parser.parse_args()
    dark, light = sorted([args.foreground, args.background])
    ratio = (light + 0.05) / (dark + 0.05)
    target = 3 if args.large else 4.5
    ok = ratio >= target
    print(f"{ratio:.4f}:1 (minimum {target}:1) {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
