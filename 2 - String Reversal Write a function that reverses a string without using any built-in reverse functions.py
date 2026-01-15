def reverse_string(input_str):
    reversed_str = ''
    for char in input_str:
        reversed_str = char + reversed_str  # Prepend each character
    return reversed_str

# Example usage
user_input = input("Enter a string to reverse: ")
result = reverse_string(user_input)
print("Reversed string:", result)
