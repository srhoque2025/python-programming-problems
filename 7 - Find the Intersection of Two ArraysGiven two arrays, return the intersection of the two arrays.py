def intersection(arr1, arr2):
    set1 = set(arr1)
    set2 = set(arr2)
    # Intersection of sets gives unique common elements
    return list(set1 & set2)

# Example usage
def main():
    print("=== Intersection of Two Arrays ===")
    arr1 = list(map(int, input("Enter first array elements separated by spaces: ").split()))
    arr2 = list(map(int, input("Enter second array elements separated by spaces: ").split()))

    result = intersection(arr1, arr2)
    print("Intersection:", result)

if __name__ == "__main__":
    main()