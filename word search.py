def word_search(board, word):

    n = len(board)
    m = len(board[0])

    def dfs(i, j, k):

        # Entire word found
        if k == len(word):
            return True

        # Invalid condition
        if (i < 0 or j < 0 or
            i >= n or j >= m or
            board[i][j] != word[k]):

            return False

        # Mark visited
        temp = board[i][j]
        board[i][j] = '#'

        # Explore 4 directions
        found = (
            dfs(i+1, j, k+1) or
            dfs(i-1, j, k+1) or
            dfs(i, j+1, k+1) or
            dfs(i, j-1, k+1)
        )

        # Backtrack
        board[i][j] = temp

        return found

    # Start DFS from every cell
    for i in range(n):
        for j in range(m):

            if dfs(i, j, 0):
                return True

    return False


# ---------- INPUT ----------

n = int(input("Enter number of rows: "))
m = int(input("Enter number of columns: "))

board = []

print("Enter board:")

for _ in range(n):

    row = input().split()
    board.append(row)

word = input("Enter word to search: ")

# ---------- FUNCTION CALL ----------

if word_search(board, word):

    print("\nWord exists in board")

else:

    print("\nWord does not exist")