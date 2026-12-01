"""Create dayNN.py from template.py, e.g. python new_day.py 1"""

import sys
from pathlib import Path

here = Path(__file__).parent
day = int(sys.argv[1])
target = here / f"day{day:02}.py"

if target.exists():
    sys.exit(f"{target.name} already exists")
target.write_text((here / "template.py").read_text().replace("DAY", f"{day:02}"))

inputs = here / "inputs"
inputs.mkdir(exist_ok=True)
(inputs / f"day{day:02}.txt").touch(exist_ok=True)

print(f"Created {target.name} and inputs/day{day:02}.txt")
