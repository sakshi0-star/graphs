def min_swaps(arr):

    n = len(arr)

    # Store (index, value)
    arrpos = list(enumerate(arr))

    # Sort by value
    arrpos.sort(key=lambda x: x[1])

    visited = [False] * n

    swaps = 0

    # Traverse array
    for i in range(n):

        # Already visited or already in correct position
        if visited[i] or arrpos[i][0] == i:
            continue

        cycle_size = 0
        j = i

        # Find cycle
        while not visited[j]:

            visited[j] = True

            j = arrpos[j][0]

            cycle_size += 1

        # If cycle exists
        if cycle_size > 1:
            swaps += (cycle_size - 1)

    return swaps


# ---------- INPUT ----------

n = int(input("Enter size of array: "))

print("Enter array elements:")

arr = list(map(int, input().split()))

# ---------- FUNCTION CALL ----------

ans = min_swaps(arr)

# ---------- OUTPUT ----------

print("\nMinimum swaps required =", ans)