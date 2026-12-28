"""Execute every notebook in the repository and report cells that raise errors.

Some cells in these notebooks are meant to raise an error, because they show
what happens when you use a function the wrong way. Errors are therefore
allowed and only listed. The script exits with a non-zero status if a notebook
cannot be read or executed.
"""

import glob
import os
import sys

import nbformat
from nbclient import NotebookClient

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    notebooks = sorted(glob.glob(os.path.join(ROOT, "*.ipynb")))
    if not notebooks:
        print("No notebooks found")
        return 1

    failed = False
    for path in notebooks:
        name = os.path.basename(path)
        try:
            nb = nbformat.read(path, as_version=4)
            nbformat.validate(nb)
            NotebookClient(
                nb, timeout=120, kernel_name="python3", allow_errors=True
            ).execute()
        except Exception as exc:  # noqa: BLE001
            failed = True
            print(f"FAIL {name}: {type(exc).__name__}: {exc}")
            continue

        errors = []
        for index, cell in enumerate(nb.cells):
            for output in cell.get("outputs", []):
                if output.get("output_type") == "error":
                    errors.append(
                        f"cell {index}: {output['ename']}: {output['evalue']}"
                    )
        print(
            f"OK   {name}: {len(nb.cells)} cells, "
            f"{len(errors)} raised an error"
        )
        for error in errors:
            print(f"       {error}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
