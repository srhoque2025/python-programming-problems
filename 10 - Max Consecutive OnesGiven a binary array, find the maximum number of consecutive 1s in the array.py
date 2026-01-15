def max_consecutive_ones(nums):
    max_count = 0
    current_count = 0

    for num in nums:
        if num == 1:
            current_count += 1
            max_count = max(max_count, current_count)
        else:
            current_count = 0  # reset count when 0 encountered
    
    return max_count

# Example usage
def main():
    print("=== Max Consecutive Ones ===")
    nums = list(map(int, input("Enter binary array elements separated by spaces (only 0s and 1s): ").split()))
    result = max_consecutive_ones(nums)
    print("Maximum consecutive 1s:", result)

if __name__ == "__main__":
    main()