"""Functional tools: lambda, map, filter, sorted(key=...)."""

students = [
    {"name": "Sara", "marks": 82},
    {"name": "Ali", "marks": 45},
    {"name": "Hina", "marks": 91},
    {"name": "Bilal", "marks": 67},
]
numbers = [1, 2, 3, 4, 5]

# lambda: a small function written as one expression
square = lambda x: x * x  # this is for demonstration; prefer def for named functions
print(square(4))

# map: apply a function to every item
print(list(map(lambda x: x * x, numbers)))
print(list(map(lambda s: s["name"].upper(), students)))

# filter: keep items where the function returns True
print(list(filter(lambda x: x % 2 == 0, numbers)))
passed = list(filter(lambda s: s["marks"] >= 50, students))
print([s["name"] for s in passed])

# sorted(key=...): the key says what to compare
ranked = sorted(students, key=lambda s: s["marks"], reverse=True)
print([s["name"] for s in ranked])
print(sorted(["banana", "kiwi", "apple"], key=len))
print(sorted(students, key=lambda s: (len(s["name"]), s["name"]))[0])

# Combined: names of passing students, highest marks first
result = map(
    lambda s: s["name"],
    sorted(
        filter(lambda s: s["marks"] >= 50, students),
        key=lambda s: s["marks"],
        reverse=True,
    ),
)
print(list(result))

# Same thing with a list comprehension (usually easier to read)
print([s["name"] for s in ranked if s["marks"] >= 50])