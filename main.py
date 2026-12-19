"""Save the Burnt Rice: a three-step kitchen rescue.

Stop the cooking on a cold wet towel, lift the clean top layer away
from the scorch in shallow spoonfuls, then let a damp towel catch the
smoky steam so the saved grains stay separate, not mushy. Stdlib only.
"""

import os

STEPS = (
    "1) Move pot onto a cold wet towel to stop cooking; lift lid, "
    "never stir. 2) Spoon top rice into a bowl in shallow layers, "
    "stopping at tan grains, leaving a buffer above scorch. "
    "3) Cover with damp towel 5 minutes to catch smoky steam, then "
    "tease grains apart with spoon tip."
)


def main() -> None:
    assert 1 <= len(STEPS) <= 280, len(STEPS)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(STEPS)


if __name__ == "__main__":
    main()
