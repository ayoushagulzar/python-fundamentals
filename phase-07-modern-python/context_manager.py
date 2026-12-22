"""Context managers: guaranteed setup and cleanup around a `with` block."""
from contextlib import contextmanager


# 1. Class-based: implement __enter__ and __exit__
class ManagedFile:
    def __init__(self, path, mode="r"):
        self.path = path
        self.mode = mode
        self.file = None

    def __enter__(self):
        print("enter: opening file")
        self.file = open(self.path, self.mode)
        return self.file  # this becomes the `as` variable

    def __exit__(self, exc_type, exc_value, traceback):
        print("exit: closing file")
        self.file.close()
        return False  # False = don't hide exceptions


# 2. Generator-based: @contextmanager
@contextmanager
def managed_file(path, mode="r"):
    print("setup: opening file")
    file = open(path, mode)
    try:
        yield file  # the `with` block runs here
    finally:
        print("cleanup: closing file")
        file.close()


# 3. __exit__ can suppress an exception by returning True
class Ignore:
    def __init__(self, error_type):
        self.error_type = error_type

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return exc_type is not None and issubclass(exc_type, self.error_type)


if __name__ == "__main__":
    with ManagedFile("demo.txt", "w") as f:
        f.write("hello from the class\n")

    with managed_file("demo.txt") as f:
        print(f.read().strip())

    # Cleanup still happens when the block fails
    try:
        with managed_file("demo.txt") as f:
            raise ValueError("something broke")
    except ValueError as e:
        print("caught:", e)

    with Ignore(ZeroDivisionError):
        1 / 0
    print("still running")
