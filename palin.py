import sys

def is_palindrome(s):
    return s == s[::-1]

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Please provide a string to check.")
        sys.exit(1)

    input_string = sys.argv[1]

    if is_palindrome(input_string):
        print(f"{input_string} is a palindrome.")
    else:
        print(f"{input_string} is not a palindrome.")
