def remove_duplicates(nums):
    if not nums:
        return 0
    
    # Initialize the slow pointer
    i = 0
    
    # Iterate with fast pointer
    for j in range(1, len(nums)):
        if nums[j] != nums[i]:
            i += 1
            nums[i] = nums[j]  # Move unique element forward
    
    return i + 1  # New length (index + 1)

# Example usage
def main():
    print("=== Remove Duplicates from Sorted Array ===")
    nums = list(map(int, input("Enter sorted array elements separated by spaces: ").split()))
    
    new_length = remove_duplicates(nums)
    print(f"New length after removing duplicates: {new_length}")
    print("Array after removal:", nums[:new_length])

if __name__ == "__main__":
    main()
