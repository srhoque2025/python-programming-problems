def first_missing_positive(nums):
    n = len(nums)
    
    # Step 1: Replace non-positive numbers and numbers > n with a placeholder (n+1)
    for i in range(n):
        if nums[i] <= 0 or nums[i] > n:
            nums[i] = n + 1
    
    # Step 2: Mark numbers present by negating the value at their corresponding index
    for i in range(n):
        val = abs(nums[i])
        if 1 <= val <= n:
            if nums[val - 1] > 0:
                nums[val - 1] = -nums[val - 1]
    
    # Step 3: The first index with a positive value indicates the missing positive integer
    for i in range(n):
        if nums[i] > 0:
            return i + 1
    
    # If all positions marked, then answer is n+1
    return n + 1

# Example usage
def main():
    print("=== First Missing Positive ===")
    nums = list(map(int, input("Enter array elements separated by spaces: ").split()))
    result = first_missing_positive(nums)
    print("First missing positive integer:", result)

if __name__ == "__main__":
    main()