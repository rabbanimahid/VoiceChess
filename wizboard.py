import chess

class WizBoard:
    def __init__(self, server=None):
        # We ignore the server argument completely for the digital version
        self.board = chess.Board()

    def push(self, move: chess.Move):
        # Update the internal chess logic
        self.board.push(move)
        # We no longer calculate or return physical robot paths!

    def parse_san(self, san_move):
        # Parses a string like 'e2e4' or 'Nf3' into a chess.Move object
        return self.board.parse_san(san_move)
        
    def is_game_over(self):
        return self.board.is_game_over()
        
    def __str__(self):
        # Allows you to print the board to the terminal
        return str(self.board)
