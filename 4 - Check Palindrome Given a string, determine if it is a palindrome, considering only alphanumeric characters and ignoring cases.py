def is_palindrome(s):
    # Filter out non-alphanumeric and convert to lowercase
    filtered_chars = [char.lower() for char in s if char.isalnum()]
    
    # Check palindrome by comparing with reverse
    return filtered_chars == filtered_chars[::-1]

# User input and result
def main():
    text = input("Enter a string to check palindrome: ")
    if is_palindrome(text):
        print("It is a palindrome.")
    else:
        print("It is not a palindrome.")

if __name__ == "__main__":
    main()