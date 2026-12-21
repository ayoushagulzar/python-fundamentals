import sys


# 1. Generator function: uses yield instead of return
def count_up_to(n):
    print("Generator started")
    i = 1
    while i <= n:
        yield i          # hand out one value, then pause here
        i += 1           # resumes from this line next time


# 2. next(): ask for one value at a time
gen = count_up_to(3)     # nothing runs yet
print(gen)
print(next(gen))         # 1
print(next(gen))         # 2
print(next(gen))         # 3
try:
    next(gen)
except StopIteration:
    print("No more values")

# A for loop calls next() for you and handles StopIteration
for number in count_up_to(3):
    print(number)

# 3. Generator expression: like a list comprehension, but with ()
squares = (x * x for x in range(5))
print(next(squares))     # 0
print(list(squares))     # [1, 4, 9, 16]  (only what is left)
print(list(squares))     # []             (already used up)

# 4. Why it saves memory
big_list = [x * x for x in range(1_000_000)]
big_gen = (x * x for x in range(1_000_000))
print("List size:     ", sys.getsizeof(big_list), "bytes")
print("Generator size:", sys.getsizeof(big_gen), "bytes")
print("Same sum:", sum(big_list) == sum(big_gen))