# 打印当前棋盘的状态，用于在找到一个解时输出棋盘布局。
def print_board(board):
    for row in board:
        print(' '.join(row))
    print()
# 判断在当前棋盘布局下，在给定的行 row 和列 col 放置皇后是否安全。检查列是否有皇后，以及检查左上和右上对角线是否有皇后。
def is_safe(board, row, col):
    # 检查列是否有皇后
    for i in range(row):
        if board[i][col] == 'Q':
            return False
    # 检查左上对角线是否有皇后
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 'Q':
            return False
    # 检查右上对角线是否有皇后
    for i, j in zip(range(row, -1, -1), range(col, len(board))):
        if board[i][j] == 'Q':
            return False
    return True
# 递归函数，用于尝试在当前棋盘布局下放置皇后。从第 0 行开始，尝试在每一列放置皇后，如果当前位置安全，则继续递归放置下一行的皇后，
# 直到放置完所有皇后或找到一个解。
def solve_n_queens(board, row, count):
    if row == len(board):
        # 找到一个解，打印棋盘
        print_board(board)
        count[0] += 1
        return
    for col in range(len(board)):
        if is_safe(board, row, col):
            # 当前位置安全，放置皇后并继续递归
            board[row][col] = 'Q'
            solve_n_queens(board, row + 1, count)
            # 回溯
            board[row][col] = '1'
# 主函数，用于读取用户输入的皇后数量 n，创建一个空的棋盘，并调用 solve_n_queens() 函数来求解 N 皇后问题。在求解完成后，
# 输出解法的数量。
def main():
    n = int(input("请输入需要放置的“皇后”数量 (n): "))
    board = [['1' for _ in range(n)] for _ in range(n)]

    count = [0]  # 解的计数器
    solve_n_queens(board, 0, count)
    print("解法的数量:", count[0])

if __name__ == "__main__":
    main()
