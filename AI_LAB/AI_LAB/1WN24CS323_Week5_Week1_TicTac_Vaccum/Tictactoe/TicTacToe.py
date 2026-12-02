import random
board = [' ' for _ in range(9)]


def display_board():
    print()
    print(board[0], '|', board[1], '|', board[2])
    print('--+---+--')
    print(board[3], '|', board[4], '|', board[5])
    print('--+---+--')
    print(board[6], '|', board[7], '|', board[8])
    print()


def check_winner(player):
    winning_positions = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] == player:
            return True

    return False


def computer_move():
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            if check_winner('O'):
                return
            board[i] = ' '

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'X'
            if check_winner('X'):
                board[i] = 'O'
                return
            board[i] = ' '

    empty_positions = [i for i in range(9) if board[i] == ' ']
    if empty_positions:
        board[random.choice(empty_positions)] = 'O'


def play_game():
    print("TIC-TAC-TOE")
    print("You are X, Computer is O")

    while True:
        display_board()

        try:
            position = int(input("Enter position (1-9): ")) - 1

            if position < 0 or position > 8 or board[position] != ' ':
                print("Invalid position!")
                continue

            board[position] = 'X'

        except ValueError:
            print("Enter a number from 1 to 9.")
            continue

        if check_winner('X'):
            display_board()
            print("Human wins!")
            break

        if ' ' not in board:
            display_board()
            print("Draw!")
            break

        # Computer move
        computer_move()

        if check_winner('O'):
            display_board()
            print("Computer wins!")
            break

        if ' ' not in board:
            display_board()
            print("Draw!")
            break


play_game()