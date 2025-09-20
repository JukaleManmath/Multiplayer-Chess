import pygame
from game import Game

# Config
WIDTH, HEIGHT = 800, 640  # Increased width for UI panels
BOARD_SIZE = 640
SQ_SIZE = BOARD_SIZE // 8
UI_PANEL_WIDTH = WIDTH - BOARD_SIZE

# Colors
LIGHT = (240, 217, 181)
DARK = (181, 136, 99)
OVERLAY = (0, 0, 0, 150)  # semi-transparent black
SELECTED = (255, 255, 0, 100)  # yellow highlight for selected piece
LEGAL_MOVE = (0, 255, 0, 100)  # green for legal moves
CHECK_WARNING = (255, 0, 0, 100)  # red for check
PANEL_BG = (50, 50, 50)
TEXT_COLOR = (255, 255, 255)

def load_images():
    pieces = {}
    piece_types = ["P", "R", "N", "B", "Q", "K"]
    colors = ["w", "b"]
    for c in colors:
        for p in piece_types:
            img = pygame.image.load(f"pieces/{c+p}.png")
            pieces[c+p] = pygame.transform.scale(img, (SQ_SIZE, SQ_SIZE))
    return pieces

def draw_board(screen, selected=None, legal_moves=None, check_square=None):
    for r in range(8):
        for c in range(8):
            color = LIGHT if (r + c) % 2 == 0 else DARK
            rect = pygame.Rect(c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE, SQ_SIZE)
            pygame.draw.rect(screen, color, rect)
            
            # Highlight selected square
            if selected and selected == (r, c):
                overlay = pygame.Surface((SQ_SIZE, SQ_SIZE), pygame.SRCALPHA)
                overlay.fill(SELECTED)
                screen.blit(overlay, (c*SQ_SIZE, r*SQ_SIZE))
            
            # Highlight legal moves
            if legal_moves and (r, c) in legal_moves:
                overlay = pygame.Surface((SQ_SIZE, SQ_SIZE), pygame.SRCALPHA)
                overlay.fill(LEGAL_MOVE)
                screen.blit(overlay, (c*SQ_SIZE, r*SQ_SIZE))
                # Draw a small circle for legal moves
                center = (c*SQ_SIZE + SQ_SIZE//2, r*SQ_SIZE + SQ_SIZE//2)
                pygame.draw.circle(screen, (0, 200, 0), center, 8)
            
            # Highlight check square
            if check_square and check_square == (r, c):
                overlay = pygame.Surface((SQ_SIZE, SQ_SIZE), pygame.SRCALPHA)
                overlay.fill(CHECK_WARNING)
                screen.blit(overlay, (c*SQ_SIZE, r*SQ_SIZE))

def draw_pieces(screen, board, images):
    for r in range(8):
        for c in range(8):
            piece = board[r][c]
            if piece != ".":
                screen.blit(images[piece], (c*SQ_SIZE, r*SQ_SIZE))

def draw_game_over(screen, message):
    # Dark overlay
    overlay = pygame.Surface((BOARD_SIZE, HEIGHT), pygame.SRCALPHA)
    overlay.fill(OVERLAY)
    screen.blit(overlay, (0, 0))

    # Message text
    font = pygame.font.SysFont("Arial", 36, bold=True)
    text = font.render(message, True, (255, 255, 255))
    rect = text.get_rect(center=(BOARD_SIZE//2, HEIGHT//2))
    screen.blit(text, rect)
    
    # Restart instruction
    font_small = pygame.font.SysFont("Arial", 20)
    restart_text = font_small.render("Press R to restart or ESC to quit", True, (200, 200, 200))
    restart_rect = restart_text.get_rect(center=(BOARD_SIZE//2, HEIGHT//2 + 50))
    screen.blit(restart_text, restart_rect)

def draw_ui_panel(screen, turn, move_history, check_status):
    # Draw UI panel background
    panel_rect = pygame.Rect(BOARD_SIZE, 0, UI_PANEL_WIDTH, HEIGHT)
    pygame.draw.rect(screen, PANEL_BG, panel_rect)
    
    # Draw turn indicator
    font_title = pygame.font.SysFont("Arial", 24, bold=True)
    turn_text = f"Turn: {'White' if turn == 'w' else 'Black'}"
    turn_surface = font_title.render(turn_text, True, TEXT_COLOR)
    screen.blit(turn_surface, (BOARD_SIZE + 10, 20))
    
    # Draw check status
    if check_status:
        font_check = pygame.font.SysFont("Arial", 18, bold=True)
        check_text = f"CHECK!"
        check_surface = font_check.render(check_text, True, (255, 0, 0))
        screen.blit(check_surface, (BOARD_SIZE + 10, 60))
    
    # Draw move history
    font_history = pygame.font.SysFont("Arial", 14)
    history_text = font_history.render("Move History:", True, TEXT_COLOR)
    screen.blit(history_text, (BOARD_SIZE + 10, 100))
    
    # Display last 10 moves
    y_offset = 130
    for i, move in enumerate(move_history[-10:]):
        move_text = f"{i+1}. {move}"
        move_surface = font_history.render(move_text, True, TEXT_COLOR)
        screen.blit(move_surface, (BOARD_SIZE + 10, y_offset))
        y_offset += 20
    
    # Draw controls
    controls_y = HEIGHT - 120
    font_controls = pygame.font.SysFont("Arial", 12)
    controls = [
        "Controls:",
        "R - Restart game",
        "ESC - Quit",
        "Click - Select/Move"
    ]
    
    for control in controls:
        control_surface = font_controls.render(control, True, TEXT_COLOR)
        screen.blit(control_surface, (BOARD_SIZE + 10, controls_y))
        controls_y += 15

def get_legal_moves(game, selected_pos):
    """Get all legal moves for the selected piece that don't leave king in check"""
    return game.get_legal_moves(selected_pos)

def find_king_position(game, color):
    """Find the position of the king for the given color"""
    king = color + "K"
    for r in range(8):
        for c in range(8):
            if game.get_piece_at((r, c)) == king:
                return (r, c)
    return None

def show_pawn_promotion_dialog(screen, color):
    """Show pawn promotion dialog and return selected piece"""
    # Create promotion dialog
    dialog_width = 200
    dialog_height = 100
    dialog_x = (BOARD_SIZE - dialog_width) // 2
    dialog_y = (HEIGHT - dialog_height) // 2
    
    # Draw dialog background
    dialog_rect = pygame.Rect(dialog_x, dialog_y, dialog_width, dialog_height)
    pygame.draw.rect(screen, (100, 100, 100), dialog_rect)
    pygame.draw.rect(screen, (255, 255, 255), dialog_rect, 2)
    
    # Draw title
    font = pygame.font.SysFont("Arial", 16, bold=True)
    title = font.render("Promote to:", True, TEXT_COLOR)
    title_rect = title.get_rect(center=(dialog_x + dialog_width//2, dialog_y + 20))
    screen.blit(title, title_rect)
    
    # Draw piece options
    pieces = ["Q", "R", "B", "N"]
    piece_width = 40
    start_x = dialog_x + (dialog_width - len(pieces) * piece_width) // 2
    
    for i, piece in enumerate(pieces):
        piece_rect = pygame.Rect(start_x + i * piece_width, dialog_y + 40, piece_width, 40)
        pygame.draw.rect(screen, (200, 200, 200), piece_rect)
        pygame.draw.rect(screen, (0, 0, 0), piece_rect, 1)
        
        # Draw piece letter
        piece_text = font.render(piece, True, (0, 0, 0))
        piece_text_rect = piece_text.get_rect(center=piece_rect.center)
        screen.blit(piece_text, piece_text_rect)
    
    pygame.display.flip()
    
    # Wait for mouse click
    while True:
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                if dialog_y + 40 <= mouse_y <= dialog_y + 80:
                    for i, piece in enumerate(pieces):
                        if start_x + i * piece_width <= mouse_x <= start_x + (i + 1) * piece_width:
                            return piece
            elif event.type == pygame.QUIT:
                return "Q"  # Default to queen
        pygame.time.wait(10)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Chess")
    clock = pygame.time.Clock()
    images = load_images()

    game = Game()
    selected = None
    running = True

    def reset_game():
        nonlocal game, selected
        game.reset_game()
        selected = None

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and game.is_game_over():
                    reset_game()
                elif event.key == pygame.K_ESCAPE:
                    running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and not game.is_game_over():
                x, y = pygame.mouse.get_pos()
                
                # Only process clicks on the board
                if x < BOARD_SIZE and y < HEIGHT:
                    r, c = y // SQ_SIZE, x // SQ_SIZE

                    if selected is None:
                        piece = game.get_piece_at((r, c))
                        if piece != "." and piece[0] == game.get_current_turn():
                            selected = (r, c)
                    else:
                        src = selected
                        dest = (r, c)
                        piece = game.get_piece_at(src)

                        # Check if clicking on a legal move
                        legal_moves = get_legal_moves(game, selected)
                        if dest in legal_moves:
                            promoted_piece = None
                            # Check for pawn promotion
                            if piece[1].lower() == "p" and (dest[0] == 0 or dest[0] == 7):
                                promoted_piece = show_pawn_promotion_dialog(screen, piece[0])
                            
                            # Make the move
                            game.make_move(src, dest, promoted_piece)
                            
                        else:
                            # Invalid move - try to select a different piece
                            piece = game.get_piece_at((r, c))
                            if piece != "." and piece[0] == game.get_current_turn():
                                selected = (r, c)
                            else:
                                selected = None

        # Get legal moves for selected piece
        legal_moves = get_legal_moves(game, selected) if selected else []
        
        # Get game state
        check_status, check_square = game.get_check_status()
        
        # Draw everything
        draw_board(screen, selected, legal_moves, check_square)
        draw_pieces(screen, game.get_board().board, images)
        draw_ui_panel(screen, game.get_current_turn(), game.get_move_history(), check_status)

        if game.is_game_over():
            draw_game_over(screen, game.get_game_message())

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()

if __name__ == "__main__":
    main()
