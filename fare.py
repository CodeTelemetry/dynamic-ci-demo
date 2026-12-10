"""Compute a single transit fare in cents."""
import argparse


def fare_cents(zones):
    if zones < 1:
        raise ValueError(f"zones must be positive (received {zones})")
    return 200 + 75 * (zones - 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("zones", type=int)
    args = parser.parse_args()
    try:
        print(fare_cents(args.zones))
    except ValueError as error:
        parser.error(str(error))
