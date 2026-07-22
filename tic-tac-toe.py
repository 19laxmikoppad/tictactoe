# Simple Tic-Tac-Toe Game (Terminal Version)

def print_board(board):
    print("\n")
    for i in range(3):
        print(" " + " | ".join(board[i * 3:(i + 1) * 3]))
        if i < 2:
            print("---+---+---")
    print()


def check_winner(board):
    win_positions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]

    for a, b, c in win_positions:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    return None


def board_full(board):
    return " " not in board


def play_game():
    while True:
        board = [" "] * 9
        current_player = "X"

        print("\n========== TIC-TAC-TOE ==========")
        print("Positions are numbered as:")
        print("1 | 2 | 3")
        print("--+---+--")
        print("4 | 5 | 6")
        print("--+---+--")
        print("7 | 8 | 9")
        print("\nType 'q' anytime to quit the game.")

        while True:
            print_board(board)

            move = input(f"Player {current_player}, enter position (1-9) or 'q': ").strip().lower()

            if move == "q":
                print("\n👋 Thanks for playing!")
                return

            if not move.isdigit():
                print("❌ Please enter a number between 1 and 9.")
                continue

            position = int(move)

            if position < 1 or position > 9:
                print("❌ Position must be between 1 and 9.")
                continue

            if board[position - 1] != " ":
                print("❌ Position already taken. Try another.")
                continue

            board[position - 1] = current_player

            # Show current state after every move
            print("\nCurrent Game State:")
            print_board(board)

            winner = check_winner(board)

            if winner:
                print(f"🎉🎊 Congratulations! Winner is '{winner}' 🏆🥳")
                break

            if board_full(board):
                print("🤝 It's a Draw! No winner this time.")
                break

            # Switch player
            if current_player == "X":
                current_player = "O"
            else:
                current_player = "X"

        choice = input("\nPlay again? (y/n): ").strip().lower()

        if choice == "q" or choice == "n":
            print("👋 Thank you for playing Tic-Tac-Toe!")
            break


# Start the game
play_game()