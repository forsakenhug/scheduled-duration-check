"""Compare intended elapsed minutes with a saved interval, offline."""
import argparse
from datetime import datetime, timedelta, timezone
import re

STAMP = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}(?::[0-9]{2}(?:\.[0-9]{1,6})?)?(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])")

def utc(value):
    if not STAMP.fullmatch(value) or value.endswith("-00:00"):
        raise ValueError("timestamps require Z or an explicit known UTC offset")
    normalized = value[:-1] + "+00:00" if value.endswith("Z") else value
    return datetime.fromisoformat(normalized).astimezone(timezone.utc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", required=True)
    parser.add_argument("--end", required=True)
    parser.add_argument("--minutes", type=int, required=True)
    args = parser.parse_args()
    try:
        if args.minutes <= 0:
            raise ValueError("expected minutes must be positive")
        start, end = utc(args.start), utc(args.end)
        if end <= start:
            raise ValueError("end must be after start in UTC")
        expected_end = start + timedelta(minutes=args.minutes)
    except (ValueError, OverflowError) as exc:
        parser.error(str(exc))
    actual_seconds = (end - start).total_seconds()
    print(f"Expected: {args.minutes} min | Observed: {actual_seconds / 60:.9g} min")
    print(f"Expected end UTC: {expected_end.isoformat()}")
    return 0 if end == expected_end else 1


if __name__ == "__main__":
    raise SystemExit(main())
