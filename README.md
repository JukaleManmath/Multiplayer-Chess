# Chess Game

A fully functional chess game implementation in Python with both command-line and graphical interfaces using Pygame.

![Chess Game Demo](game_img/demo.png)

## Features

### Core Game Features
- **Complete Chess Rules**: All standard chess rules implemented including:
  - Piece movement validation for all pieces (Pawn, Rook, Knight, Bishop, Queen, King)
  - Castling (kingside and queenside)
  - En passant capture
  - Pawn promotion
  - Check and checkmate detection
  - Stalemate detection
- **Move Validation**: Prevents illegal moves and checks if moves would leave the king in check
- **Game State Management**: Tracks king and rook movement for castling eligibility
- **Turn Management**: Alternates between white and black players

### User Interface
- **Graphical Interface**: Beautiful Pygame-based GUI with:
  - Visual piece selection and move highlighting
  - Legal move indicators (green circles)
  - Check warning (red highlight on king)
  - Move history display
  - Turn indicator
  - Game over notifications
- **Command-Line Interface**: Simple text-based interface for quick games
- **Interactive Controls**:
  - Click to select pieces and make moves
  - Pawn promotion dialog
  - Restart functionality (R key)
  - Quit option (ESC key)

### Technical Features
- **Modular Design**: Separate classes for game logic and UI
- **Extensible Architecture**: Easy to add AI players or network functionality
- **Performance Optimized**: Efficient move validation and board state management

## Installation

### Prerequisites
- Python 3.7 or higher
- Pygame library

### Setup
1. Clone or download this repository
2. Install required dependencies:
   ```bash
   pip install pygame
   ```
3. Ensure the `pieces/` folder contains the chess piece images:
   - `wP.png`, `wR.png`, `wN.png`, `wB.png`, `wQ.png`, `wK.png` (white pieces)
   - `bP.png`, `bR.png`, `bN.png`, `bB.png`, `bQ.png`, `bK.png` (black pieces)

## Usage

### Graphical Interface (Recommended)
Run the Pygame-based graphical interface:
```bash
python ui.py
```

**Controls:**
- **Mouse Click**: Select pieces and make moves
- **R Key**: Restart the game (when game is over)
- **ESC Key**: Quit the game

### Command-Line Interface
For a simple text-based interface:
```bash
python main.py
```

**Input Format:**
- Enter moves in algebraic notation (e.g., `e2e4`, `g1f3`)
- Type `quit` to exit

## Project Structure

```
Chess/
├── main.py          # Command-line interface
├── ui.py            # Graphical interface with Pygame
├── board.py         # Core game logic and board management
├── pieces/          # Chess piece images
│   ├── wP.png       # White pieces (P, R, N, B, Q, K)
│   └── bP.png       # Black pieces (P, R, N, B, Q, K)
└── README.md        # This file
```

## Game Rules Implemented

### Piece Movements
- **Pawn**: Forward movement, diagonal capture, two-square initial move, en passant
- **Rook**: Horizontal and vertical movement
- **Knight**: L-shaped movement (2+1 squares)
- **Bishop**: Diagonal movement
- **Queen**: Combines rook and bishop movements
- **King**: One square in any direction, castling

### Special Rules
- **Castling**: Kingside (O-O) and queenside (O-O-O) when conditions are met
- **En Passant**: Pawn capture when opponent moves two squares
- **Pawn Promotion**: Automatic promotion to Queen (with UI selection dialog)
- **Check/Checkmate**: Full validation with game end detection
- **Stalemate**: Draw condition detection

## Development Status

This is a **work in progress** chess implementation with the following completed features:

### ✅ Completed
- Complete chess rule implementation
- Graphical user interface
- Move validation and game state management
- Check/checkmate/stalemate detection
- Castling and en passant
- Pawn promotion

### 🔄 Planned Improvements
- AI player implementation
- Network multiplayer support
- Move notation (PGN) support
- Game save/load functionality
- Performance optimizations
- Additional UI enhancements

## Contributing

This project is open for contributions! Areas where help would be appreciated:

- **AI Implementation**: Add computer opponent using minimax algorithm
- **Network Play**: Implement multiplayer over network
- **Code Optimization**: Improve move generation and validation performance
- **UI Enhancements**: Better graphics, animations, sound effects
- **Testing**: Add comprehensive test suite
- **Documentation**: Improve code documentation and tutorials

## Technical Notes

### Architecture
The codebase follows a modular design:
- `Board` class handles all game logic and state
- `ui.py` manages the graphical interface
- `main.py` provides a simple command-line interface

### Performance Considerations
- Move validation uses efficient algorithms
- Board state is managed with 2D array representation
- Legal move generation optimizes for real-time gameplay

### Extensibility
The current architecture makes it easy to add:
- AI players by implementing move evaluation
- Network functionality by serializing game state
- Different game variants by extending the Board class
- Multiple UI themes by modifying the rendering code

## License

This project is open source. Feel free to use, modify, and distribute according to your needs.

## Acknowledgments

- Chess piece images are standard representations
- Pygame library for excellent game development framework
- Standard chess rules and notation systems

---

**Note**: This is a work-in-progress implementation. While all basic chess rules are functional, advanced features like AI opponents and network play are planned for future development.
