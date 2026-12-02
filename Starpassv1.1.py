"""Generate passwords locally or review basic composition."""
import argparse
from getpass import getpass
import secrets
import string
import sys
import time

ALPHABET = string.ascii_letters + string.digits + "!@#$%^&*"
PUNCTUATION = string.punctuation
DEFAULT_LENGTH = 24


def generate(length):
    if not 1 <= length <= 1024:
        raise ValueError("Enter a length from 1 to 1024.")
    return "".join(secrets.choice(ALPHABET) for _ in range(length))


def review(password):
    print(f"Length: {len(password)}")
    print(f"Uppercase: {'yes' if any(c.isupper() for c in password) else 'no'}")
    print(f"Lowercase: {'yes' if any(c.islower() for c in password) else 'no'}")
    print(f"Digits: {'yes' if any(c.isdigit() for c in password) else 'no'}")
    print(f"Punctuation: {'yes' if any(c in PUNCTUATION for c in password) else 'no'}")
    print("Composition alone cannot measure guessability or detect reused passwords.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", type=int, metavar="LENGTH")
    parser.add_argument("--animate", action="store_true", help="Animate the interactive banner")
    args = parser.parse_args()
    try:
        if args.generate is not None:
            print(generate(args.generate))
            return
        if not sys.stdin.isatty():
            parser.error("use --generate LENGTH outside an interactive terminal")
        print("+--------------------------+\n|        * STARPASS *      |\n+--------------------------+")
        if args.animate and sys.stdout.isatty():
            for frame in ("*", "**", "***"):
                print(f"\rReady {frame}", end="", flush=True)
                time.sleep(0.12)
            print()
        choice = input("[1] Generate  [2] Review composition  [Enter] Exit\n> ").strip()
        if choice == "1":
            length = input(f"Length [{DEFAULT_LENGTH}]: ").strip()
            print(generate(int(length) if length else DEFAULT_LENGTH))
        elif choice == "2":
            review(getpass("Password: "))
        elif choice:
            parser.error("choose 1 or 2")
    except ValueError as error:
        parser.error(str(error))
    except (EOFError, KeyboardInterrupt):
        parser.exit(130, "\nCancelled.\n")


if __name__ == "__main__":
    main()
