import sys
import string


def main():
    """Count the number of upper letters, lower letters, punctuation marks,
     spaces and digits in a text."""
    if len(sys.argv) > 2:
        print("AssertionError: more than one argument is provided")
        return
    elif len(sys.argv) == 1 or not sys.argv[1]:
        print("What is the text to count?")
        text = sys.stdin.readline()
    else:
        text = sys.argv[1]
    upper = 0
    lower = 0
    punctuation = 0
    digits = 0
    spaces = 0
    for char in text:
        if char.isupper():
            upper += 1
        if char.islower():
            lower += 1
        if char in string.punctuation:
            punctuation += 1
        if char.isspace():
            spaces += 1
        if char.isdigit():
            digits += 1
    print(f"The text contains {len(text)} characters:")
    print(f"{upper} upper letters")
    print(f"{lower} lower letters")
    print(f"{punctuation} punctuation marks")
    print(f"{spaces} spaces")
    print(f"{digits} digits")


if __name__ == "__main__":
    main()
