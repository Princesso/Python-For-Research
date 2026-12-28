# Python For Research

Notebooks with notes and examples from learning Python for research. They cover numbers and basic calculations, the `math` and `random` modules, booleans, math functions with NumPy, and sequences such as lists, tuples, ranges and strings.

## Notebooks

| Notebook | Topics |
| --- | --- |
| [Numbers and basic calculations.ipynb](Numbers%20and%20basic%20calculations.ipynb) | Exponents, division, `math`, `random`, booleans and comparisons |
| [Math Functions.ipynb](Math%20Functions.ipynb) | `math`, NumPy arrays, namespaces, `dir` and `help` |
| [Sequences.ipynb](Sequences.ipynb) | Lists, tuples, tuple packing and unpacking, ranges |
| [Strings.ipynb](Strings.ipynb) | Indexing, slicing, membership, concatenation and splitting |

A few cells raise an error on purpose, to show what happens when an operation is used the wrong way. For example, `math.sqrt` does not accept a list, `false` is not the same as `False`, tuples have no `sum` method, and a string cannot be joined to an integer without `str()`.

## Setup

You need Python 3.12 or newer.

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install jupyterlab
jupyter lab
```

Then open any of the notebooks and run the cells in order.

## Checks

To execute every notebook from the command line:

```sh
pip install -r requirements-dev.txt
python scripts/check_notebooks.py
```

The script runs each notebook and lists the cells that raise an error. It fails if a notebook cannot be read or executed. GitHub Actions runs the same check on Python 3.12 and 3.13.
