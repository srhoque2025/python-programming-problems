def merge_sorted_arrays(arr1, arr2)
    merged = []
    i, j = 0, 0

    # Traverse both arrays
    while i  len(arr1) and j  len(arr2)
        if arr1[i] = arr2[j]
            merged.append(arr1[i])
            i += 1
        else
            merged.append(arr2[j])
            j += 1

    # Append remaining elements if any
    while i  len(arr1)
        merged.append(arr1[i])
        i += 1

    while j  len(arr2)
        merged.append(arr2[j])
        j += 1

    return merged

# Example usage
def main()
    print(=== Merge Sorted Arrays ===)
    arr1 = list(map(int, input(Enter first sorted array elements separated by spaces ).split()))
    arr2 = list(map(int, input(Enter second sorted array elements separated by spaces ).split()))

    result = merge_sorted_arrays(arr1, arr2)
    print(Merged sorted array, result)

if __name__ == __main__
    main()