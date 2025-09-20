"""
Chess Game State Management
Handles game logic, move validation, and state management separate from UI
"""

from board import Board


class Game:
    """Main game class that manages chess game state and logic"""
    
    def __init__(self):
        self.board = Board()
        self.current_turn = "w"  # 'w' for white, 'b' for black
        self.game_over = False
        self.game_message = ""
        self.move_history = []
        self.check_status = False
        self.check_square = None
        
    def reset_game(self):
        """Reset the game to initial state"""
        self.board = Board()
        self.current_turn = "w"
        self.game_over = False
        self.game_message = ""
        self.move_history = []
        self.check_status = False
        self.check_square = None
    
    def get_current_turn(self):
        """Get the current player's turn"""
        return self.current_turn
    
    def get_board(self):
        """Get the current board state"""
        return self.board
    
    def get_move_history(self):
        """Get the move history"""
        return self.move_history
    
    def get_check_status(self):
        """Get current check status"""
        return self.check_status, self.check_square
    
    def is_game_over(self):
        """Check if the game is over"""
        return self.game_over
    
    def get_game_message(self):
        """Get the current game message"""
        return self.game_message
    
    def make_move(self, src, dest, promotion_piece=None):
        """
        Attempt to make a move and update game state
        
        Args:
            src: Source position (row, col)
            dest: Destination position (row, col)
            promotion_piece: Piece to promote to (for pawn promotion)
            
        Returns:
            bool: True if move was successful, False otherwise
        """
        if self.game_over:
            return False
            
        piece = self.board.get_piece(src)
        
        # Validate basic move conditions
        if not self._validate_basic_move(src, dest, piece):
            return False
        
        # Make the move
        self.board.make_move(src, dest, promotion_piece)
        
        # Record move in history
        move_notation = self._format_move_notation(src, dest)
        self.move_history.append(move_notation)
        
        # Switch turns
        self.current_turn = "b" if self.current_turn == "w" else "w"
        
        # Check for game end
        self._check_game_end()
        
        return True
    
    def get_legal_moves(self, position):
        """
        Get all legal moves for a piece at the given position
        
        Args:
            position: (row, col) position of the piece
            
        Returns:
            list: List of legal destination positions
        """
        if not position or self.game_over:
            return []
        
        r, c = position
        piece = self.board.get_piece(position)
        if piece == "." or piece[0] != self.current_turn:
            return []
        
        legal_moves = []
        piece_type = piece[1].lower()
        piece_color = piece[0]
        
        # Check all squares for legal moves
        for r2 in range(8):
            for c2 in range(8):
                dest = (r2, c2)
                
                # Use unified move validation
                if self._is_legal_move(position, dest, piece_type):
                    # Check if move leaves king in check
                    if not self.board.would_move_leave_king_in_check(position, dest, piece_color):
                        legal_moves.append(dest)
        
        return legal_moves
    
    def _validate_basic_move(self, src, dest, piece):
        """Validate basic move conditions"""
        if piece == ".":
            return False
        
        if piece[0] != self.current_turn:
            return False
        
        target = self.board.get_piece(dest)
        if target != "." and target[0] == piece[0]:
            return False  # Cannot capture own piece
        
        return True
    
    def _is_legal_move(self, src, dest, piece_type):
        """
        Unified move validation using piece type
        
        Args:
            src: Source position
            dest: Destination position  
            piece_type: Type of piece ('p', 'r', 'n', 'b', 'q', 'k')
            
        Returns:
            bool: True if move is legal according to piece rules
        """
        # Route to appropriate piece validation method
        if piece_type == "p":
            return self.board.pawn_legal_move(src, dest)
        elif piece_type == "r":
            return self.board.rook_legal_move(src, dest)
        elif piece_type == "n":
            return self.board.knight_legal_move(src, dest)
        elif piece_type == "b":
            return self.board.bishop_legal_move(src, dest)
        elif piece_type == "q":
            return self.board.queen_legal_moves(src, dest)
        elif piece_type == "k":
            return self.board.king_legal_moves(src, dest)
        else:
            return False
    
    def _format_move_notation(self, src, dest):
        """Format move in algebraic notation"""
        src_file = chr(ord('a') + src[1])
        src_rank = str(8 - src[0])
        dest_file = chr(ord('a') + dest[1])
        dest_rank = str(8 - dest[0])
        return f"{src_file}{src_rank} → {dest_file}{dest_rank}"
    
    def _check_game_end(self):
        """Check if the game has ended and update game state"""
        # Check for game end (check the current player's turn)
        result = self.board.check_for_game_end(self.current_turn)
        
        if result:
            if "Checkmate" in result or "Stalemate" in result:
                self.game_over = True
                self.game_message = result
                self.check_status = False
                self.check_square = None
            elif "Check" in result:
                self.check_status = True
                self.check_square = self._find_king_position(self.current_turn)
            else:
                self.check_status = False
                self.check_square = None
        else:
            self.check_status = False
            self.check_square = None
    
    def _find_king_position(self, color):
        """Find the position of the king for the given color"""
        king = color + "K"
        for r in range(8):
            for c in range(8):
                if self.board.get_piece((r, c)) == king:
                    return (r, c)
        return None
    
    def get_piece_at(self, position):
        """Get piece at given position"""
        return self.board.get_piece(position)
    
    def print_board(self):
        """Print the current board state"""
        self.board.print_board()
