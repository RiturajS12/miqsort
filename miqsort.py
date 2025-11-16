def miqsort(arr):
    import math

    def insertion_sort(a):
        for i in range(1, len(a)):
            key = a[i]
            j = i - 1
            while j >= 0 and a[j] > key:
                a[j + 1] = a[j]
                j -= 1
            a[j + 1] = key
        return a

    def merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def merge_sort(a):
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        left = merge_sort(a[:mid])
        right = merge_sort(a[mid:])
        return merge(left, right)

    def hybrid(a, depth, max_depth):
        if len(a) < 16:
            return insertion_sort(a)

        if depth > max_depth:
            return merge_sort(a)

        pivot = a[len(a) // 2]
        left  = [x for x in a if x < pivot]
        mid   = [x for x in a if x == pivot]
        right = [x for x in a if x > pivot]

        return hybrid(left, depth + 1, max_depth) + mid + hybrid(right, depth + 1, max_depth)

    if len(arr) == 0:
        return arr

    max_depth = 2 * math.log2(len(arr))

    return hybrid(arr, 0, max_depth)
