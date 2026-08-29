SIZE = 19

board = [[0 for _ in range(SIZE)] for _ in range(SIZE)]

def print_board(board):
    size = len(board)
    for row in range(size):
        for col in range(size):
            print(board[row][col], end=" ")
        print()

def place_stone(board, row, col, player):
    if player not in (1, 2):
        return False
    if not 0 <= row < len(board):
        return False
    if not 0 <= col < len(board):
        return False
    if board[row][col] != 0:
        return False
    board[row][col] = player
    return True

def count_direction(board, row, col, row_step, col_step, player):
    cnt = 0
    while ((0 <= (row + row_step) < len(board)
        and 0 <= (col + col_step) < len(board))
        and board[row+row_step][col+col_step] == player):
        cnt += 1
        row += row_step
        col += col_step
    return cnt

def check_win(board, row, col, player):
    directions = [
        (0, 1),
        (1, 0),
        (1, 1),
        (1, -1)
    ]
    for step in directions:
        row_step, col_step = step
        total = 1 + count_direction(board, row, col, row_step, col_step, player) + count_direction(board, row, col, -row_step, -col_step, player) 
        if total >= 5:
            return True
    return False

def main():
    black, white = 1, 2

    current_player = black
    cnt = 0
    while True:
        if current_player == black:
            print("輪到黑棋")
        else:
            print("輪到白棋")
        print("請輸入列與行(例如 10 8)")
        row, col = input().split()
        row, col = int(row) - 1, int(col) - 1
        success = place_stone(board, row, col, current_player)
        if success:
            print_board(board)
            cnt += 1
            if check_win(board, row, col, current_player):
                if current_player == black:
                    print("黑棋勝利！")
                else:
                    print("白棋勝利！")
                break
            elif cnt == len(board) ** 2:
                print("和局！")
                break
            else:
                current_player = black if current_player == white else white
        else:
            print("無法在此位置落子")

if __name__ == "__main__":
    main()