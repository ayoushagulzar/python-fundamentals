"""
Type hints are LABELS that say what kind of data goes in and comes out.
Python does NOT enforce them when the program runs. They are for:
  1. You (reading code later)
  2. Your editor (autocomplete + red squiggles)
  3. Tools like mypy (catch bugs before running)
"""

from typing import Callable, Literal, TypedDict

# ---------------------------------------------------------------
# 1. VARIABLES — `name: type = value`
# ---------------------------------------------------------------

age: int = 19
name: str = "Ali"
height: float = 5.9
is_student: bool = True

# ---------------------------------------------------------------
# 2. FUNCTIONS — label inputs, and `-> type` labels the output
# ---------------------------------------------------------------

def greet(name: str, times: int = 1) -> str:  # returns string
    return f"Hello {name}! " * times

def log(message: str) -> None:  # None returns nothing
    print(f"[LOG] {message}")

# ---------------------------------------------------------------
# 3. COLLECTIONS — say what's INSIDE the box (Python 3.9+)
# ---------------------------------------------------------------

scores: list[int] = [90, 85, 77]
prices: dict[str, float] = {"apple": 100.5, "mango": 200.0}
point: tuple[int, int] = (3, 4)
unique_tags: set[str] = {"ai", "python"}

def average(numbers: list[float]) -> float:
    return sum(numbers) / len(numbers)

# ---------------------------------------------------------------
# 4. "MAYBE NOTHING" —  X | None
# prev version style (before 3.10):  Optional[X] means X or None
# ---------------------------------------------------------------

users = {1: "Ali", 2: "Ahmed"}

# when we use Optional we need to import it from typing
def find_user(user_id: int) -> str | None:
    return users.get(user_id)  # get gives None if the key is missing

# ---------------------------------------------------------------
# 5. "ONE OF SEVERAL" — Union or the | symbol
# ---------------------------------------------------------------

# when we use Union we need to import it from typing
def to_text(value: int | float | str) -> str:  # same as "value: Union[int, float, str]" -> prev versions
    return str(value)

# ---------------------------------------------------------------
# 6. FUNCTIONS AS INPUTS — Callable[[inputs], output]
# ---------------------------------------------------------------

# func: Callable[[int], int] -> the function we are passing
def apply(func: Callable[[int], int], x: int) -> int:
    return func(x)

def double(n: int) -> int:
    return n * 2

# ---------------------------------------------------------------
# 7. TYPE ALIASES — give a long type a short name
# ---------------------------------------------------------------

Vector = list[float]  # e.g. an AI embedding

def dot(a: Vector, b: Vector) -> float:
    return sum(x * y for x, y in zip(a, b))

# zip(a, b) pairs items by position: zip([1,2,3], [4,5,6]) -> (1,4), (2,5), (3,6)
# It stops at the shorter list.

# ---------------------------------------------------------------
# 8. TypedDict and Literal
# ---------------------------------------------------------------

# TypedDict: says which keys a dict has and the type of each value
class Student(TypedDict):
    name: str
    roll_no: int
    cgpa: float

# Literal: only these exact values are allowed
def sort_students(students: list[Student], by: Literal["name", "cgpa"]) -> list[Student]:
    return sorted(students, key=lambda s: s[by])

# ---------------------------------------------------------------
# 9. LESSON: hints are NOT enforced at runtime
# ---------------------------------------------------------------
def add(a: int, b: int) -> int:
    return a + b


if __name__ == "__main__":
    print(greet("Ali", 2))
    log("program started")
    print("average:", average([90, 85, 77]))

    user = find_user(3)
    if user is None:
        print("user not found")
    else:
        print("found:", user.upper())

    print(to_text(3.14))
    print("apply double:", apply(double, 21))
    print("dot product:", dot([1.0, 2.0], [3.0, 4.0]))

    students: list[Student] = [
        {"name": "Sara", "roll_no": 1, "cgpa": 3.4},
        {"name": "Ali", "roll_no": 2, "cgpa": 3.1},
    ]
    print("by name:", sort_students(students, "name"))
    print("by cgpa:", sort_students(students, "cgpa"))
    # mypy would reject: sort_students(students, "age")

    # Python runs this happily — it does NOT check hints:
    print("add('hi', 'there') =", add("hi", "there"))

    # -> mypy will report: Argument 1 to "add" has incompatible type "str"