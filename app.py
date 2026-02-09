import sys


def greet(name: str, upper: bool = False) -> str:
    msg = f"Hello there, {name}!"
    return msg.upper() if upper else msg


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else "World"
    upper = "--upper" in sys.argv
    print(greet(name, upper=upper))


if __name__ == "__main__":
    main()
