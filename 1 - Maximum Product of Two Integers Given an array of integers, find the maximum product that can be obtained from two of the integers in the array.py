def max_product_of_two(nums):
    if len(nums) < 2:
        return "Array must contain at least two integers."

    nums.sort()
    product1 = nums[-1] * nums[-2]  # Two largest
    product2 = nums[0] * nums[1]    # Two smallest (could be negative)
    return max(product1, product2)

def main():
    print("=== Maximum Product of Two Integers ===")
    try:
        # Get input from user as a space-separated list of integers
        user_input = input("Enter a list of integers separated by spaces: ")
        nums = list(map(int, user_input.strip().split()))
        result = max_product_of_two(nums)
        print("Maximum product of two integers:", result)
    except ValueError:
        print("Invalid input. Please enter only integers.")

if __name__ == "__main__":
    main()
