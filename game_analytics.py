
import pandas as pd

def build_game_analysis(board):

    material = {
        "P": 1,
        "N": 3,
        "B": 3,
        "R": 5,
        "Q": 9,
        "K": 0
    }

    white = 0
    black = 0

    for piece in board.piece_map().values():
        value = material.get(piece.symbol().upper(), 0)

        if piece.color:
            white += value
        else:
            black += value

    data = {
        "Metric": [
            "White Material",
            "Black Material",
            "Legal Moves",
            "Check",
            "Game Over"
        ],
        "Value": [
            white,
            black,
            board.legal_moves.count(),
            board.is_check(),
            board.is_game_over()
        ]
    }

    return pd.DataFrame(data)
