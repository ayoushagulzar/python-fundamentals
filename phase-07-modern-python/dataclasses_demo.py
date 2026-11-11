"""
A dataclass is a class whose main job is to HOLD DATA.
You list the fields (with type hints) and Python auto-writes the boring
methods for you: __init__, __repr__ (nice printing), __eq__ (comparison).
It does NOT check types at runtime (mypy does, before running).
"""

from dataclasses import dataclass, field, asdict


# ---------------------------------------------------------------
# 1. PROBLEM: a normal class — lots of repetitive code
# ---------------------------------------------------------------
class StudentOld:
    def __init__(self, name: str, age: int, gpa: float):
        self.name = name
        self.age = age
        self.gpa = gpa

    def __repr__(self) -> str:
        return f"StudentOld(name={self.name!r}, age={self.age}, gpa={self.gpa})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, StudentOld):
            return NotImplemented
        return (self.name, self.age, self.gpa) == (other.name, other.age, other.gpa)


# ---------------------------------------------------------------
# 2. SOLUTION: same thing as a dataclass — few lines of code
# ---------------------------------------------------------------
@dataclass
class Student:
    name: str
    age: int
    gpa: float


# ---------------------------------------------------------------
# 3. DEFAULT VALUES (fields with defaults must come LAST)
# ---------------------------------------------------------------
@dataclass
class Course:
    title: str
    credits: int = 3


# --------------------------------------------------------------------
# 4. MUTABLE DEFAULTS (list/dict) — use field(default_factory=...)
#    `skills: list[str] = []` is an ERROR because every object would
#    share the same list. default_factory makes a fresh one each time.
# --------------------------------------------------------------------
@dataclass
class Engineer:
    name: str
    skills: list[str] = field(default_factory=list)

    def learn(self, skill: str) -> None:
        self.skills.append(skill)


# ---------------------------------------------------------------
# 5. __post_init__ — run extra code/validation after __init__
# ---------------------------------------------------------------
@dataclass
class BankAccount:
    owner: str
    balance: float = 0.0

    def __post_init__(self) -> None:
        if self.balance < 0:
            raise ValueError("Balance can not be negative!")


# ---------------------------------------------------------------
# 6. @dataclass(...) takes on/off switches (all False by default):
#   frozen=True -> object can't be changed after creation (immutable)
#                  Great for configs and settings.
#   order=True  -> can compare/sort objects with <, >
#                  (compares fields from top to bottom)
# ---------------------------------------------------------------
@dataclass(frozen=True)
class ModelConfig:
    model_name: str = "gpt_4.0"
    temperature: float = 0.7
    max_tokens: int = 256


@dataclass(order=True)
class Score:
    points: int
    player: str


# ---------------------------------------------------------------
# 7. MY OWN: Student from magic_methods.py, rebuilt with order=True
#    gpa comes first so comparisons use it; name is skipped.
#    Replaces the hand-written __init__, __str__, __lt__, __gt__.
# ---------------------------------------------------------------
@dataclass(order=True)
class RankedStudent:  # new name, because "Student" is already used above
    gpa: float
    name: str = field(compare=False)  # don't use name when comparing


if __name__ == "__main__":
    # the file's "test drive": runs only with `python dataclasses_demo.py`, not on import

    # old vs new -- same behaviour
    print(StudentOld("Ali", 19, 3.6))
    s1 = Student("Ali", 19, 3.6)
    s2 = Student("Ali", 19, 3.6)
    print(s1)  # tests the auto-written __repr__

    print("Equal?", s1 == s2)  # True .. __eq__ was auto-written

    print(Course("Python"))  # credits = 3 (default)

    e = Engineer("Ahmed")
    e.learn("type hints")
    e.learn("dataclasses")
    print(e)

    try:
        BankAccount("Sara", -50)
    except ValueError as error:
        print("Validation worked:", error)

    cfg = ModelConfig()
    print(cfg)

    # "# type: ignore[code]" tells mypy to skip that one error on this line (Python ignores it)
    try:
        cfg.temperature = 1.5  # type: ignore[misc]  # intentional: proves frozen works
    except Exception as error:
        print("Frozen worked:", type(error).__name__)  # prints the name of the error

    # proving "order" works by sorting (sorted() is a built-in function)
    leaderboard = sorted([Score(50, "Zara"), Score(90, "Asad"), Score(70, "Alisha")])
    print("Sorted:", [s.player for s in leaderboard])

    # prove RankedStudent works
    student1 = RankedStudent(3.7, "Ayousha")
    student2 = RankedStudent(3.2, "Ali")
    print("student1 > student2?", student1 > student2)   # True (compares gpa only)
    print("Sorted:", sorted([student1, student2]))       # lowest GPA first
    
    # asdict(obj) -> turns a dataclass object into a dict (useful for saving as JSON)
    print("as dict:", asdict(s1))

    # Dataclasses do NOT check types at runtime:
    bad = Student("Ali", "nineteen", 3.6)  # type: ignore[arg-type]  # intentional
    print("no runtime check:", bad)  # accepted, even though age should be int