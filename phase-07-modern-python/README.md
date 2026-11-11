# Phase 07 – Modern Python

Language features that modern libraries like Pydantic, FastAPI and LangChain depend on. Everything here is built into Python, so there's nothing to `pip install` except `mypy` for checking.

Needs Python 3.10+ (for the `X | None` syntax). Tested with Python 3.14.

## Contents

| Topic | File | Status |
| --- | --- | --- |
| Type hints | `type_hints.py` | Done |
| dataclasses | `dataclasses_demo.py` | Done |
| pathlib | `pathlib_demo.py` | Planned |
| Generators and `yield` | `generators.py` | Planned |
| Context managers (`with`) | `context_managers.py` | Planned |
| lambda, map, filter, `sorted(key=...)` | `functional_tools.py` | Planned |

Run any file with `py <file>.py` from inside this folder.

## Type hints

> Type hints are labels that say what kind of data goes in and comes out. **Python does not check them at runtime. mypy does, before the code runs.**

| I want to say… | Write |
| --- | --- |
| a variable is an int | `age: int = 19` |
| a function takes a str, returns a str | `def greet(name: str) -> str:` |
| a function returns nothing | `-> None` |
| a list of ints | `list[int]` |
| a dict from str to float | `dict[str, float]` |
| exactly two ints | `tuple[int, int]` |
| a str **or nothing** | `str \| None` (old style: `Optional[str]`) |
| an int **or** a str | `int \| str` (old style: `Union[int, str]`) |
| a function taking an int, returning an int | `Callable[[int], int]` |
| a short name for a long type | `Vector = list[float]` (type alias) |
| anything at all (turns checking off, so avoid) | `Any` |

- `str | None` is the most useful one. It forces me to check for `None` before using the value.
- `zip(a, b)` pairs items by position: `zip([1,2,3], [4,5,6])` gives `(1,4), (2,5), (3,6)`. The `dot()` example uses it for a dot product.

## dataclasses

> `@dataclass` is for classes that mainly hold data. Python auto-writes `__init__`, `__repr__` and `__eq__` from the field list. Fields need type hints. It does **not** check types at runtime.

| Feature | How | What it does |
| --- | --- | --- |
| Basic | `@dataclass` | Writes `__init__`, `__repr__`, `__eq__` |
| Default value | `credits: int = 3` | Fields with defaults go last |
| List/dict default | `field(default_factory=list)` | A fresh list per object (a plain `[]` is an error) |
| Validation | `def __post_init__(self):` | Runs right after `__init__` |
| Immutable | `@dataclass(frozen=True)` | Changing a field raises `FrozenInstanceError` |
| Comparable | `@dataclass(order=True)` | Enables `<`, `>`, `sorted()`; compares fields top to bottom |
| Skip a field in comparisons | `field(compare=False)` | |
| To dictionary | `asdict(obj)` | Useful before `json.dump()` |

`RankedStudent` in `dataclasses_demo.py` rebuilds the `Student` class from `phase-04-object-oriented-programming/magic_methods.py`: 4 lines replace the hand-written `__init__`, `__str__`, `__lt__` and `__gt__`.

**dataclass or Pydantic?** Data my own code creates → `@dataclass`. Data from outside (users, APIs, LLM outputs) → Pydantic, which looks almost the same but really validates types.

## Checking with mypy

```
py -m pip install mypy
mypy type_hints.py dataclasses_demo.py
```

- `Success: no issues found` means every label matches how the code uses it.
- `# type: ignore[code]` at the end of a line skips that one error. I use it only for mistakes made on purpose in the demos. Any extra note goes in a separate comment: `# type: ignore[misc]  # intentional`.

## Common mistakes and fixes

| Symptom | Cause | Fix |
| --- | --- | --- |
| Wrong type passed, but the program still runs | Python ignores hints | Run `mypy` |
| `ValueError: mutable default <class 'list'> for field ... is not allowed` | `skills: list[str] = []` | `field(default_factory=list)` |
| `TypeError: non-default argument follows default argument` | A field without a default after one with a default | Put defaulted fields last |
| `TypeError: '>' not supported` between two dataclass objects | `order=True` missing | `@dataclass(order=True)` |
| mypy: `Invalid "type: ignore" comment` | Text after the ignore code in the same comment | Start a new comment with `#` |

## References

- [Python Type Checking (Guide)](https://realpython.com/python-type-checking/) (Real Python)
- [dataclasses](https://docs.python.org/3/library/dataclasses.html) (Python docs)
- [mypy documentation](https://mypy.readthedocs.io/)
- [Pydantic](https://docs.pydantic.dev/latest/) (next step after dataclasses)