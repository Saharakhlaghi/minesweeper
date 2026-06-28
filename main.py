
import random
def create_board(size, num_bombs):
    board = [[' ' for _ in range(size)] for _ in range(size)]
    bomb_positions = set()
    while len(bomb_positions) < num_bombs:
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        bomb_positions.add((x, y))
        board[x][y] = 'X'
    return board, bomb_positions


def print_board(board):
    size = len(board)
    print("  " + " ".join(map(str, range(size))))
    for i, row in enumerate(board):
        print(f"{i} " + " ".join(row))

def check_loss(board, x, y):
    return board[x][y] == 'X'

def calculate_numbers(board):
    size = len(board)
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for x in range(size):
        for y in range(size):
            if board[x][y] == 'X':
                continue
            count = 0
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < size and 0 <= ny < size and board[nx][ny] == 'X':
                    count += 1
            board[x][y] = str(count) if count > 0 else '0'


def reveal_zeros(board, revealed_board, x, y):
    size = len(board)
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

    if revealed_board[x][y] != '#' or board[x][y] != '0':
        return

    revealed_board[x][y] = board[x][y]

    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < size and 0 <= ny < size:
            if revealed_board[nx][ny] == '#':  
                if board[nx][ny] == '0': 
                    reveal_zeros(board, revealed_board, nx, ny)
                else:
                    revealed_board[nx][ny] = board[nx][ny]  


def get_player_input(board, revealed_board):
    while True:
        action = input("Action (Flag: 'F', Reveal: 'R', Quit: 'Q'): ").strip().upper()
        if action not in ['F', 'R', 'Q']:
            print("Please enter only 'F', 'R', or 'Q'.")
            continue

        if action == 'Q':
            return None, None, 'Q'

        try:
            x = int(input("Enter row number: "))
            y = int(input("Enter column number: "))
        except ValueError:
            print("Please enter numeric values.")
            continue

        if not (0 <= x < len(board) and 0 <= y < len(board[0])):
            print("Coordinates are out of range.")
            continue

        if action == 'F':
            if revealed_board[x][y] == '#':
                return x, y, 'F'
            else:
                print("This cell is already revealed.")
        elif action == 'R':
            if revealed_board[x][y] == '#':
                return x, y, 'R'
            else:
                print("This cell is already revealed.")


def check_flags(board, revealed_board):
    size = len(board)
    for x in range(size):
        for y in range(size):
            if revealed_board[x][y] == 'F' and board[x][y] != 'X':
                return False
            if revealed_board[x][y] != 'F' and board[x][y] == 'X':
                return False
    return True

def play_game(size, num_bombs):
    board, bomb_positions = create_board(size, num_bombs)
    calculate_numbers(board)
    revealed_board = [['#' for _ in range(size)] for _ in range(size)]
    game_over = False

    while not game_over:
        print_board(revealed_board)
        x, y, action = get_player_input(board, revealed_board)

        if action == 'Q':
            print("Game stopped. Final flag check...")
            if check_flags(board, revealed_board):
                print("🎉 Congratulations! You won! All flags are correctly placed.")
            else:
                print("😞 Sorry, flags are incorrectly placed. You lost.")
            break
        elif action == 'F':
            revealed_board[x][y] = 'F'
        elif action == 'R':
            if check_loss(board, x, y):
                print("💥 Boom! You hit a bomb! Game over.")
                print("Original board:")
                print_board(board)
                game_over = True
            else:
                if board[x][y] == '0':
                    reveal_zeros(board, revealed_board, x, y)
                else:
                    revealed_board[x][y] = board[x][y]


if __name__ == "__main__":
    size = int(input("Enter board size (e.g., 5 for 5x5): "))
    num_bombs = int(input("Enter the number of bombs: "))
    play_game(size, num_bombs)
