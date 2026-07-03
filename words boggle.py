def word_boggle(board, words):

    n = len(board)
    m = len(board[0])

    result = []

    # 8 directions
    dirs = [
        (-1,-1), (-1,0), (-1,1),
        (0,-1),          (0,1),
        (1,-1),  (1,0),  (1,1)
    ]

    def exists(word):

        def dfs(i, j, k):

            if k == len(word):
                return True

            if (i < 0 or j < 0 or
                i >= n or j >= m or
                board[i][j] != word[k]):

                return False

            temp = board[i][j]
            board[i][j] = '#'

            found = False

            for dx, dy in dirs:

                found |= dfs(i + dx, j + dy, k + 1)

            board[i][j] = temp

            return found

        for i in range(n):
            for j in range(m):

                if dfs(i, j, 0):
                    return True

        return False
9
    # Check all words
    for word in words:

        if exists(word):
            result.append(word)

    return result


# ---------- INPUT ----------

n = int(input("Enter rows: "))
m = int(input("Enter columns: "))

board = []

print("Enter board:")

for _ in range(n):

    row = input().split()
    board.append(row)

k = int(input("Enter number of words: "))

words = []

print("Enter words:")

for _ in range(k):
    words.append(input())

# ---------- FUNCTION CALL ----------

ans = word_boggle(board, words)

# ---------- OUTPUT ----------

print("\nWords found:")

for word in ans:
    print(word)