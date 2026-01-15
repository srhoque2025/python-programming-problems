def find_duplicates(nums):
    duplicates = []
    for i in range(len(nums)):
        index = abs(nums[i]) - 1  # Use value as index (1-based to 0-based)
        if nums[index] < 0:
            duplicates.append(abs(nums[i]))
        else:
            nums[index] = -nums[index]  # Mark visited by negation
    return duplicates

# Example usage
def main():
    print("=== Find All Duplicates in an Array ===")
    nums = list(map(int, input("Enter array elements separated by spaces: ").split()))
    result = find_duplicates(nums)
    print("Duplicates:", result)

if __name__ == "__main__":
    main()