def rotate_array(arr, k):
    n = len(arr)
    if n == 0:
        return arr
    k = k % n  # Handle cases where k > n

    # Rotate right by slicing
    return arr[-k:] + arr[:-k]

# Input from user
def main():
    print("=== Rotate Array ===")
    try:
        nums = list(map(int, input("Enter array elements separated by spaces: ").split()))
        k = int(input("Enter number of positions to rotate: "))
        rotated = rotate_array(nums, k)
        print("Rotated array:", rotated)
    except ValueError:
        print("Please enter valid integers.")

if __name__ == "__main__":
    main()