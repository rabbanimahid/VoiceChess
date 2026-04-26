import wizboard
import chess
import visualGUI as gui
import speech_movement
import pygame

class DigitalVoiceGame:
    def __init__(self):
        # Pass None so it doesn't try to connect to physical hardware
        self.board = wizboard.WizBoard(None) 

    def run(self):
        visualGUI.createVisualBoard()
        print("Welcome to Digital Wizard Chess!")
        print("Press the SPACEBAR, then speak your move (e.g., 'e2 to e4').")

        while True:
            # Handle Pygame events so the window doesn't freeze
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                
                # Trigger voice recognition ONLY when Spacebar is pressed
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    print("Listening... Speak your move now:")
                    move_str = speech_movement.detect_moves()
                    
                    if move_str and move_str != "robots":
                        try:
                            # Validate and format the move using your logic
                            parsedMove = chess.Move.from_uci(self.board.parse_san(move_str[0:4]).uci())
                            
                            # 1. Update the chess logic board
                            self.board.push(parsedMove)
                            
                            # 2. Update the Pygame Visual Board
                            visualGUI.execute_text_move(parsedMove.uci())
                            print(f"Move {parsedMove.uci()} executed.")
                            
                        except ValueError:
                            print("Invalid move detected from voice. Please try again.")

            # Draw the chessboard background and pieces
            gui.draw_board(visualGUI.screen)
            for row in visualGUI.board:
                for piece in row:
                    if piece:
                        gui.draw_piece(visualGUI.screen, piece.name, piece.row, piece.column, piece.alternatePosition)
            
            pygame.display.flip()

# Initialize and run
if __name__ == "__main__":
    visualGUI = gui.VisualGUI(1000, 800)
    visualGUI.initialize()
    game = DigitalVoiceGame()
    game.run()
