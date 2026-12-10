"""Compute a single transit fare in cents."""
import argparse


def fare_cents(zones):
    if zones < 1:
        raise ValueError("zones must be positive")
    return 200 + 50 * (zones - 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("zones", type=int)
    args = parser.parse_args()
    try:
        print(fare_cents(args.zones))
    except ValueError as error:
        parser.error(str(error))
