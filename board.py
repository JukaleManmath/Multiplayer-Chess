class Board:
    """
    Chess board class that handles all game logic including:
    - Board state management
    - Move validation for all pieces
    - Special moves (castling, en passant, pawn promotion)
    - Check/checkmate/stalemate detection
    """
    
    def __init__(self):
        self.board = [["bR","bN","bB","bQ","bK","bB","bN","bR"],
                      ["bP","bP","bP","bP","bP","bP","bP","bP"],
                      [".",".",".",".",".",".",".","."],
                      [".",".",".",".",".",".",".","."],
                      [".",".",".",".",".",".",".","."],
                      [".",".",".",".",".",".",".","."],
                      ["wP","wP","wP","wP","wP","wP","wP","wP"],
                      ["wR","wN","wB","wQ","wK","wB","wN","wR"]]
        
        self.white_king_moved = False
        self.black_king_moved = False
        self.white_rook_moved = {"a": False, "h": False}
        self.black_rook_moved = {"a": False, "h": False}
        
        # En passant tracking
        self.en_passant_target = None  # Square where en passant capture can occur
        
    def print_board(self):
        """Print the current board state to console"""
        for i in range(8):
            print(8 -i, end=" ")
            for j in range(8):
                ch = self.board[i][j]
                if "b" in ch:
                    print(ch[1].lower(), end=" ")
                elif "w" in ch:
                    print(ch[1].upper(), end=" ")
                else:
                    print(ch, end=" ")
            print()
        print("  a b c d e f g h")

    
    def find_move(self, s):
        """Convert algebraic notation (e.g., 'e2e4') to board coordinates"""
        src, dest = s[:2], s[2:]
        file ={"a":0,
            "b":1,
            "c":2,
            "d":3,
            "e":4,
            "f":5,
            "g":6,
            "h":7}
        
        return [8 - int(src[1]), file[src[0]]], [8-int(dest[1]), file[dest[0]]]
    
    def make_move(self, src, dest, promotion_piece=None):
        ia, ib = src
        ic, id = dest

        piece = self.board[ia][ib]
        target = self.board[ic][id]

        # --- Handle en passant capture ---
        if (piece[1].lower() == "p" and 
            self.en_passant_target == dest and 
            target == "."):
            # Remove the captured pawn
            captured_row = ia  # Same row as moving pawn
            self.board[captured_row][id] = "."
            self.board[ic][id] = self.board[ia][ib]
            self.board[ia][ib] = "."
        # --- Normal move (capture or empty) ---
        elif target == "." or piece[0] != target[0]:
            self.board[ic][id] = self.board[ia][ib]
            self.board[ia][ib] = "."
        else:
            print("invalid move")
            return

        # --- Handle pawn promotion ---
        if piece[1].lower() == "p" and (ic == 0 or ic == 7):
            if promotion_piece:
                self.promote_pawn(dest, promotion_piece)
            else:
                # Default to queen if no promotion piece specified
                self.promote_pawn(dest, "Q")

        # --- Update flags for king/rook movement ---
        if piece == "wK":
            self.white_king_moved = True
        elif piece == "bK":
            self.black_king_moved = True
        elif piece == "wR":
            if src == (7, 0):  # a1
                self.white_rook_moved["a"] = True
            elif src == (7, 7):  # h1
                self.white_rook_moved["h"] = True
        elif piece == "bR":
            if src == (0, 0):  # a8
                self.black_rook_moved["a"] = True
            elif src == (0, 7):  # h8
                self.black_rook_moved["h"] = True

        # --- Handle en passant target square ---
        self.en_passant_target = None
        if piece[1].lower() == "p" and abs(ic - ia) == 2:
            # Pawn moved two squares, set en passant target
            self.en_passant_target = (ia + (ic - ia) // 2, ib)

        # --- Handle castling rook moves ---
        if piece == "wK":
            # White kingside castling (e1 → g1)
            if src == (7, 4) and dest == (7, 6):
                self.board[7][5] = "wR"  # rook moves h1 → f1
                self.board[7][7] = "."
                self.white_rook_moved["h"] = True
            # White queenside castling (e1 → c1)
            elif src == (7, 4) and dest == (7, 2):
                self.board[7][3] = "wR"  # rook moves a1 → d1
                self.board[7][0] = "."
                self.white_rook_moved["a"] = True

        elif piece == "bK":
            # Black kingside castling (e8 → g8)
            if src == (0, 4) and dest == (0, 6):
                self.board[0][5] = "bR"  # rook moves h8 → f8
                self.board[0][7] = "."
                self.black_rook_moved["h"] = True
            # Black queenside castling (e8 → c8)
            elif src == (0, 4) and dest == (0, 2):
                self.board[0][3] = "bR"  # rook moves a8 → d8
                self.board[0][0] = "."
                self.black_rook_moved["a"] = True

    
    def get_piece(self, src):
        row , file = src
        return self.board[row][file]
    
    def promote_pawn(self, position, promotion_piece):
        """Promote a pawn to the specified piece"""
        row, col = position
        piece = self.board[row][col]
        
        if piece[1].lower() != "p":
            return False  # Not a pawn
        
        # Validate promotion piece
        valid_pieces = ["Q", "R", "B", "N"]
        if promotion_piece.upper() not in valid_pieces:
            return False
        
        # Promote the pawn
        self.board[row][col] = piece[0] + promotion_piece.upper()
        return True
    
    def would_move_leave_king_in_check(self, src, dest, color):
        """Check if a move would leave the king in check"""
        # Backup current board state
        backup_src = self.board[src[0]][src[1]]
        backup_dest = self.board[dest[0]][dest[1]]
        
        # Make the move temporarily
        self.board[dest[0]][dest[1]] = self.board[src[0]][src[1]]
        self.board[src[0]][src[1]] = "."
        
        # Find the king position (it might have moved)
        king_pos = None
        for r in range(8):
            for c in range(8):
                if self.board[r][c] == color + "K":
                    king_pos = (r, c)
                    break
            if king_pos:
                break
        
        # Check if king is under attack
        opponent = "w" if color == "b" else "b"
        in_check = self.is_square_attacked(king_pos, opponent) if king_pos else False
        
        # Restore board state
        self.board[src[0]][src[1]] = backup_src
        self.board[dest[0]][dest[1]] = backup_dest
        
        return in_check
    
    def pawn_legal_move(self, src, dest):
        r1, f1 = src
        r2, f2 = dest

        piece = self.board[r1][f1]
        target = self.board[r2][f2]

        direction = -1 if piece[0] == "w" else 1   # white moves up, black moves down
        start_row = 6 if piece[0] == "w" else 1

        # --- Forward moves ---
        # Single step forward
        if r2 == r1 + direction and f2 == f1 and target == ".":
            return True

        # Double step forward from starting rank
        if r1 == start_row and r2 == r1 + 2 * direction and f2 == f1:
            if self.board[r1 + direction][f1] == "." and target == ".":
                return True

        # --- Captures ---
        if r2 == r1 + direction and abs(f2 - f1) == 1:
            if target != "." and target[0] != piece[0]:  # enemy piece
                return True

        # --- En passant capture ---
        if (r2 == r1 + direction and abs(f2 - f1) == 1 and 
            target == "." and self.en_passant_target == dest):
            return True

        # Otherwise illegal
        return False

    def knight_legal_move(self, src, dest):
        direction = [[-2,-1], [-2, 1],
                     [2 ,-1], [2, 1],
                     [-1, 2], [1, 2],
                     [-1, -2], [1, -2]]
        
        r1, f1 = src
        r2, f2 = dest

        piece = self.board[r1][f1]
        target = self.board[r2][f2]
        # color = "white" if piece[0] == "w" else "black"

        if 0<= r2 < 8 and 0 <= f2 < 8:
            for r , f in direction:
                nr = r1 + r
                nf = f1 + f
                if r2 == nr and f2 == nf and (target == "." or target[0] != piece[0]):
                    return True
            
            return False
                    
    def rook_legal_move(self, src, dest):
        r1, f1 = src
        r2, f2 = dest

        piece = self.board[r1][f1]
        target = self.board[r2][f2]

        # Must be same row or same column
        if not (r1 == r2 or f1 == f2):
            return False

        # Cannot capture own piece
        if target != "." and target[0] == piece[0]:
            return False

        # Moving along the row (horizontal)
        if r1 == r2:
            step = 1 if f2 > f1 else -1
            for c in range(f1 + step, f2, step):
                if self.board[r1][c] != ".":
                    return False

        # Moving along the column (vertical)
        if f1 == f2:
            step = 1 if r2 > r1 else -1
            for r in range(r1 + step, r2, step):
                if self.board[r][f1] != ".":
                    return False

        return True

    def bishop_legal_move(self, src, dest):
        r1, f1 = src
        r2, f2 = dest

        piece = self.board[r1][f1]
        target = self.board[r2][f2]

        # Must be diagonal
        if abs(r1 - r2) != abs(f1 - f2):
            return False

        # Cannot capture own piece
        if target != "." and target[0] == piece[0]:
            return False

        # Determine step direction
        x = 1 if r2 > r1 else -1
        y = 1 if f2 > f1 else -1

        i, j = r1 + x, f1 + y
        while (i, j) != (r2, f2):
            if self.board[i][j] != ".":
                return False
            i += x
            j += y

        return True


    def queen_legal_moves(self, src, dest):
        """Queen combines rook and bishop movements"""
        return self.rook_legal_move(src, dest) or self.bishop_legal_move(src, dest)
    
    def king_legal_moves(self, src, dest):
        r1, f1 = src
        r2, f2 = dest

        piece = self.board[r1][f1]
        target = self.board[r2][f2]

        # --- Normal King Moves (1 square any direction) ---
        if abs(r1 - r2) <= 1 and abs(f1 - f2) <= 1:
            if target != "." and target[0] == piece[0]:
                return False
            # Cannot move into check
            if self.is_square_attacked((r2, f2), "w" if piece[0] == "b" else "b"):
                return False
            return True

        # --- Castling ---
        color = piece[0]  # 'w' or 'b'

        if color == "w" and r1 == 7 and f1 == 4:  # White king starts on e1
            # Kingside castling (e1 → g1)
            if r2 == 7 and f2 == 6:
                if not self.white_king_moved and not self.white_rook_moved["h"]:
                    if self.board[7][5] == "." and self.board[7][6] == ".":
                        # Squares must not be under attack
                        if not self.is_square_attacked((7, 4), "b") \
                        and not self.is_square_attacked((7, 5), "b") \
                        and not self.is_square_attacked((7, 6), "b"):
                            return True

            # Queenside castling (e1 → c1)
            if r2 == 7 and f2 == 2:
                if not self.white_king_moved and not self.white_rook_moved["a"]:
                    if self.board[7][1] == "." and self.board[7][2] == "." and self.board[7][3] == ".":
                        if not self.is_square_attacked((7, 4), "b") \
                        and not self.is_square_attacked((7, 3), "b") \
                        and not self.is_square_attacked((7, 2), "b"):
                            return True

        if color == "b" and r1 == 0 and f1 == 4:  # Black king starts on e8
            # Kingside castling (e8 → g8)
            if r2 == 0 and f2 == 6:
                if not self.black_king_moved and not self.black_rook_moved["h"]:
                    if self.board[0][5] == "." and self.board[0][6] == ".":
                        if not self.is_square_attacked((0, 4), "w") \
                        and not self.is_square_attacked((0, 5), "w") \
                        and not self.is_square_attacked((0, 6), "w"):
                            return True

            # Queenside castling (e8 → c8)
            if r2 == 0 and f2 == 2:
                if not self.black_king_moved and not self.black_rook_moved["a"]:
                    if self.board[0][1] == "." and self.board[0][2] == "." and self.board[0][3] == ".":
                        if not self.is_square_attacked((0, 4), "w") \
                        and not self.is_square_attacked((0, 3), "w") \
                        and not self.is_square_attacked((0, 2), "w"):
                            return True

        return False
    
    def is_legal_move(self, src, dest, piece_type):
        """
        Unified move validation method
        
        Args:
            src: Source position (row, col)
            dest: Destination position (row, col)
            piece_type: Type of piece ('p', 'r', 'n', 'b', 'q', 'k')
            
        Returns:
            bool: True if move is legal according to piece rules
        """
        piece_type = piece_type.lower()
        
        if piece_type == "p":
            return self.pawn_legal_move(src, dest)
        elif piece_type == "r":
            return self.rook_legal_move(src, dest)
        elif piece_type == "n":
            return self.knight_legal_move(src, dest)
        elif piece_type == "b":
            return self.bishop_legal_move(src, dest)
        elif piece_type == "q":
            return self.queen_legal_moves(src, dest)
        elif piece_type == "k":
            return self.king_legal_moves(src, dest)
        else:
            return False
            
    
    def is_square_attacked(self, square, attacker_color):
        """Check if a square is attacked by pieces of the given color"""
        r2, f2 = square

        for i in range(8):
            for j in range(8):
                attacker = self.board[i][j]
                if attacker == "." or attacker[0] != attacker_color:
                    continue
                
                piece_type = attacker[1].lower()

                if piece_type == "p":
                    # Pawns attack differently from movement
                    direction = -1 if attacker_color == "w" else 1
                    if (i + direction, j - 1) == (r2, f2) or (i + direction, j + 1) == (r2, f2):
                        return True
                else:
                    # Use unified move validation for other pieces
                    if self.is_legal_move((i, j), square, piece_type):
                        return True
                
        return False

            
    def check_for_game_end(self, current_color):
        def find_king(king):
            for i in range(8):
                for j in range(8):
                    if self.board[i][j] == king:
                        return (i, j)
            return None

        # Locate the king
        king_pos = find_king(current_color + "K")
        if not king_pos:
            return f"{current_color} king missing from board!"

        # Is the king in check?
        opponent = "w" if current_color == "b" else "b"
        is_checked = self.is_square_attacked(king_pos, opponent)

        # Try all possible moves for current_color
        has_legal_move = False
        for i in range(8):
            for j in range(8):
                piece = self.board[i][j]
                if piece != "." and piece[0] == current_color:
                    src = (i, j)
                    ptype = piece[1].lower()
                    
                    for r in range(8):
                        for f in range(8):
                            dest = (r, f)
                            
                            # Use unified move validation
                            if self.is_legal_move(src, dest, ptype):
                                # Simulate the move
                                backup_src = self.board[i][j]
                                backup_dest = self.board[r][f]
                                self.board[r][f] = self.board[i][j]
                                self.board[i][j] = "."

                                # Find king again (important if king moved)
                                new_king_pos = find_king(current_color + "K")
                                still_in_check = self.is_square_attacked(new_king_pos, opponent)

                                # Undo move
                                self.board[i][j] = backup_src
                                self.board[r][f] = backup_dest

                                if not still_in_check:
                                    has_legal_move = True
                                    break
                        if has_legal_move:
                            break
                if has_legal_move:
                    break
            if has_legal_move:
                break

        # Decide game result
        if is_checked and not has_legal_move:
            return f"Checkmate! {opponent.upper()} wins."
        elif not is_checked and not has_legal_move:
            return "Stalemate! Game drawn."
        elif is_checked:
            return "Check!"
        else:
            return None  # game continues




                
                        
