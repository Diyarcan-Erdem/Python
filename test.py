import chess
import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 800
SQUARE_SIZE = WIDTH // 8

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LIGHT_BROWN = (240, 217, 181)
DARK_BROWN = (181, 136, 99)
JAPANESE_PINK = (255, 183, 197)  # Sakura-inspired background

# Piece unicode symbols (kept for reference, but using icons now)
PIECES = {
    'P': '♙', 'R': '♖', 'N': '♘', 'B': '♗', 'Q': '♕', 'K': '♔',
    'p': '♟', 'r': '♜', 'n': '♞', 'b': '♝', 'q': '♛', 'k': '♚'
}

def draw_board(screen):
    for row in range(8):
        for col in range(8):
            color = LIGHT_BROWN if (row + col) % 2 == 0 else DARK_BROWN
            pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def draw_piece_icon(screen, piece_type, x, y, color):
    center_x = x + SQUARE_SIZE // 2
    center_y = y + SQUARE_SIZE // 2
    size = SQUARE_SIZE // 3
    outline_color = BLACK if color == WHITE else WHITE
    outline_width = 2

    if piece_type in ['P', 'p']:  # Pawn
        pygame.draw.circle(screen, outline_color, (center_x, center_y), size // 2 + outline_width)
        pygame.draw.circle(screen, color, (center_x, center_y), size // 2)
        # Add base
        pygame.draw.rect(screen, outline_color, (center_x - size//4, center_y + size//3, size//2, outline_width*2))
        pygame.draw.rect(screen, color, (center_x - size//4 + outline_width, center_y + size//3 + outline_width, size//2 - 2*outline_width, outline_width))
    elif piece_type in ['R', 'r']:  # Rook
        pygame.draw.rect(screen, outline_color, (x + size//2 - outline_width, y + size//2 - outline_width, size + 2*outline_width, size + 2*outline_width))
        pygame.draw.rect(screen, color, (x + size//2, y + size//2, size, size))
        # Add notches
        notch_size = size // 4
        for i in range(3):
            pygame.draw.rect(screen, outline_color, (x + size//2 + i*notch_size, y + size//2 - outline_width, notch_size, outline_width*2))
            pygame.draw.rect(screen, outline_color, (x + size//2 + i*notch_size, y + size//2 + size, notch_size, outline_width*2))
    elif piece_type in ['N', 'n']:  # Knight
        # Horse head shape
        points = [
            (center_x - size//2, center_y + size//2),
            (center_x - size//4, center_y - size//2),
            (center_x + size//4, center_y - size//4),
            (center_x + size//2, center_y + size//4),
            (center_x + size//4, center_y + size//2)
        ]
        pygame.draw.polygon(screen, outline_color, [(p[0] + outline_width, p[1]) for p in points] + [(p[0] - outline_width, p[1]) for p in points[::-1]])
        pygame.draw.polygon(screen, color, points)
    elif piece_type in ['B', 'b']:  # Bishop
        # Mitre shape
        points = [
            (center_x, center_y - size//2),
            (center_x - size//3, center_y + size//2),
            (center_x + size//3, center_y + size//2)
        ]
        pygame.draw.polygon(screen, outline_color, [(p[0] + outline_width, p[1]) for p in points] + [(p[0] - outline_width, p[1]) for p in points[::-1]])
        pygame.draw.polygon(screen, color, points)
        # Add cross
        pygame.draw.line(screen, outline_color, (center_x, center_y - size//4), (center_x, center_y + size//4), 2)
        pygame.draw.line(screen, outline_color, (center_x - size//4, center_y), (center_x + size//4, center_y), 2)
    elif piece_type in ['Q', 'q']:  # Queen
        pygame.draw.circle(screen, outline_color, (center_x, center_y), size // 2 + outline_width)
        pygame.draw.circle(screen, color, (center_x, center_y), size // 2)
        # Add crown points
        for i in range(5):
            angle = i * 72
            dx = int((size // 2 + outline_width) * pygame.math.Vector2(1, 0).rotate(angle).x)
            dy = int((size // 2 + outline_width) * pygame.math.Vector2(1, 0).rotate(angle).y)
            pygame.draw.circle(screen, outline_color, (center_x + dx, center_y + dy), outline_width)
    elif piece_type in ['K', 'k']:  # King
        # Crown with cross
        pygame.draw.polygon(screen, outline_color, [
            (center_x - size//2 - outline_width, center_y + size//2),
            (center_x - size//4, center_y - size//2 - outline_width),
            (center_x, center_y - size//4 - outline_width),
            (center_x + size//4, center_y - size//2 - outline_width),
            (center_x + size//2 + outline_width, center_y + size//2)
        ])
        pygame.draw.polygon(screen, color, [
            (center_x - size//2, center_y + size//2),
            (center_x - size//4, center_y - size//2),
            (center_x, center_y - size//4),
            (center_x + size//4, center_y - size//2),
            (center_x + size//2, center_y + size//2)
        ])
        # Cross
        pygame.draw.line(screen, outline_color, (center_x, center_y - size//4), (center_x, center_y + size//4), 2)
        pygame.draw.line(screen, outline_color, (center_x - size//4, center_y), (center_x + size//4, center_y), 2)

def draw_pieces(screen, board):
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece:
            row = 7 - (square // 8)
            col = square % 8
            x = col * SQUARE_SIZE
            y = row * SQUARE_SIZE
            color = WHITE if piece.color == chess.WHITE else BLACK
            draw_piece_icon(screen, piece.symbol(), x, y, color)

def get_square_from_mouse(pos):
    x, y = pos
    col = x // SQUARE_SIZE
    row = 7 - (y // SQUARE_SIZE)
    return chess.square(col, row)

def main():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Chess with Bot - Japanese Theme")
    clock = pygame.time.Clock()

    board = chess.Board()
    selected_square = None
    player_color = chess.WHITE
    bot_color = chess.BLACK

    running = True
    while running:
        screen.fill(JAPANESE_PINK)  # Japanese-inspired background
        draw_board(screen)
        draw_pieces(screen, board)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and board.turn == player_color:
                square = get_square_from_mouse(event.pos)
                if selected_square is None:
                    if board.piece_at(square) and board.piece_at(square).color == player_color:
                        selected_square = square
                else:
                    move = chess.Move(selected_square, square)
                    if move in board.legal_moves:
                        board.push(move)
                        selected_square = None
                        # Bot's turn
                        if not board.is_game_over() and board.turn == bot_color:
                            legal_moves = list(board.legal_moves)
                            if legal_moves:
                                bot_move = random.choice(legal_moves)
                                board.push(bot_move)
                    else:
                        selected_square = None

        if board.is_game_over():
            font = pygame.font.SysFont(None, 50)
            text = font.render("Game Over", True, BLACK)
            screen.blit(text, (WIDTH//2 - 100, HEIGHT//2 - 25))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main() 
