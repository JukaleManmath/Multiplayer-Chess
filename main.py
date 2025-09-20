from game import Game

def main():
    """Main command-line interface for chess game"""
    game = Game()
    game.print_board()
    
    print("Chess Game - Command Line Interface")
    print("Enter moves in format: e2e4 (source to destination)")
    print("Type 'quit' to exit")
    print()

    while not game.is_game_over():
        current_turn = game.get_current_turn()
        color_name = "White" if current_turn == "w" else "Black"
        
        move = input(f"Enter move for {color_name}: ")

        if move.lower() == "quit":
            break

        try:
            # Parse move notation (e.g., "e2e4")
            if len(move) != 4:
                print("Invalid move format. Use format like 'e2e4'")
                continue
                
            src, dest = game.board.find_move(move)
            piece = game.get_piece_at(src)

            if piece == ".":
                print("No piece at source square.")
                continue

            if piece[0] != current_turn:
                print("Illegal: wrong color moving.")
                continue

            # Attempt to make the move
            if game.make_move(src, dest):
                game.print_board()
                
                # Check if game ended
                if game.is_game_over():
                    print(game.get_game_message())
                    break
                    
                # Show check status
                check_status, check_square = game.get_check_status()
                if check_status:
                    print("CHECK!")
                    
            else:
                print(f"Illegal {piece} move.")

        except Exception as e:
            print(f"Invalid move: {e}")

    print("Game ended. Thanks for playing!")

if __name__ == "__main__":
    main()
