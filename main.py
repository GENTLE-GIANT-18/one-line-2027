# one-line-2027: hand the 2027 one-liner to the make.fun gate.
#
# The prediction lives in entry.txt beside this file. This script does not
# invent the line and does not polish it: it reads the stored line and
# places it, exactly as written, at /output/entry.txt, where the sealed
# scorer looks. A line only reaches the judge when it is 1 to 200
# characters, so the script prints the character count and bails out when
# the stored file holds nothing but whitespace.

import pathlib
import sys


PREDICTION_FILE = "entry.txt"
GATE_PATH = pathlib.Path("/output/entry.txt")
FLOOR = 1
CEILING = 200


def fetch_prediction() -> str:
    """Pull the 2027 line out of the file stored next to this script."""
    here = pathlib.Path(__file__).resolve().parent
    return (here / PREDICTION_FILE).read_text(encoding="utf-8")


def place_prediction(prediction: str) -> int:
    """Drop the prediction at the scored path and report its length."""
    if prediction.strip() == "":
        print("stored prediction is blank, nothing to place", file=sys.stderr)
        return 1
    GATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    GATE_PATH.write_text(prediction, encoding="utf-8")
    print(f"prediction placed: {len(prediction)} characters at {GATE_PATH}")
    if not FLOOR <= len(prediction) <= CEILING:
        print(
            f"prediction is {len(prediction)} characters, outside "
            f"the {FLOOR}-{CEILING} gate",
            file=sys.stderr,
        )
    return 0


def go() -> int:
    """Fetch the stored prediction and place it for the scorer."""
    return place_prediction(fetch_prediction())


raise SystemExit(go())
