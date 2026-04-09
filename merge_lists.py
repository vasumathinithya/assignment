def merge_sorted_lists(list1, list2):
    merged = []
    i = j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] < list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    merged.extend(list1[i:])
    merged.extend(list2[j:])

    return merged


list1 = list(map(int, input("Enter sorted list 1: ").split()))
list2 = list(map(int, input("Enter sorted list 2: ").split()))

print("Merged list:", merge_sorted_lists(list1, list2))