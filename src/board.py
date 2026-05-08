from const import *
from square import *
from piece import *
from move import Move

class Board:
    def __init__(self):
        self.squares = [[Square(row, col) for col in range(COLS)] for row in range(ROWS)]
        self.last_move = None
        self._create()
        self._add_piece("white")
        self._add_piece("black")

    def move(self, piece, move):
        initial = move.initial
        final = move.final

        # Console board move update
        self.squares[initial.row][initial.col].piece = None
        self.squares[final.row][final.col].piece = piece

        #Move
        piece.moved = True

        #clear valid moves
        piece.clear_moves()

        #set last move
        self.last_move = move




    def valid_move(self, piece, move):
        return move in piece.moves

    def calc_moves(self, piece, row, col):
        #Calculate all the Valid moves for a piece

        def pawn_moves():
            #Steps
            steps = 1 if piece.moved else 2

            # Vertical Moves
            start = row + piece.dir
            end = row + (piece.dir * (1 + steps))
            for move_row in range(start, end, piece.dir):
                if Square.in_range(move_row):
                    if self.squares[move_row][col].isempty():
                        # create finial square
                        initial = Square(row, col)
                        final = Square(move_row, col)
                        move = Move(initial, final)


                        piece.add_move(move)
                    else:
                        break

            # Diagonal Moves
            possible_move_row = row + piece.dir
            possible_move_cols = [col-1, col+1]
            for possible_move_col in possible_move_cols:
                if Square.in_range(possible_move_row, possible_move_col):
                    if self.squares[possible_move_row][possible_move_col].has_rival_piece(piece.color):
                        initial = Square(row,col)
                        final = Square(possible_move_row, possible_move_col)
                        move = Move(initial, final)
                        piece.add_move(move)

        def knight_moves():
            possible_moves = [
                (row - 2, col + 1),
                (row - 2, col - 1),
                (row + 2, col + 1),
                (row + 2, col - 1),
                (row + 1, col + 2),
                (row + 1, col - 2),
                (row - 1, col + 2),
                (row - 1, col - 2),
            ]

            for possible_move in possible_moves:
                possible_move_row, possible_move_col = possible_move
                if Square.in_range(possible_move_row, possible_move_col):
                    if self.squares[possible_move_row][possible_move_col].isempty_or_rival(piece.color):
                        # create squares
                        initial = Square(row, col)
                        final = Square(possible_move_row, possible_move_col)
                        # move
                        move = Move(initial, final)
                        piece.add_move(move)

        def straight_moves(incrs):
            for incr in incrs:
                row_incr, col_incr = incr
                possible_move_row = row + row_incr
                possible_move_col = col + col_incr

                while True:
                    if Square.in_range(possible_move_row, possible_move_col):
                        # new move
                        initial = Square(row, col)
                        final = Square(possible_move_row, possible_move_col)
                        move = Move(initial, final)

                        #empty
                        if self.squares[possible_move_row][possible_move_col].isempty():
                            piece.add_move(move)
                        #rival
                        if self.squares[possible_move_row][possible_move_col].has_rival_piece(piece.color):
                            piece.add_move(move)
                            break

                        # has team piece
                        if self.squares[possible_move_row][possible_move_col].has_team_piece(piece.color):
                            break

                    #not in range
                    else: break

                    # Increments
                    possible_move_row = possible_move_row + row_incr
                    possible_move_col =  possible_move_col + col_incr

        def king_moves():
            adjs = [
                (row + 1, col + 1),
                (row + 1, col - 1),
                (row + 1, col + 0),
                (row - 1, col + 1),
                (row - 1, col - 1),
                (row - 1, col + 0),
                (row + 0, col + 1),
                (row + 0, col - 1),
            ]

            for possible_move in adjs:
                possible_move_row, possible_move_col = possible_move
                if Square.in_range(possible_move_row, possible_move_col):
                    if self.squares[possible_move_row][possible_move_col].isempty_or_rival(piece.color):
                        # create squares
                        initial = Square(row, col)
                        final = Square(possible_move_row, possible_move_col)
                        # move
                        move = Move(initial, final)
                        piece.add_move(move)

            # castle move



        if isinstance(piece, Pawn):
            pawn_moves()

        if isinstance(piece, Knight):
            knight_moves()


        if isinstance(piece, Bishop):
            straight_moves([
                (-1, 1),
                (-1, -1),
                (1, 1),
                (1, -1)
            ])

        if isinstance(piece, Rook):
            straight_moves([
                (-1, 0),
                (1, 0),
                (0, 1),
                (0, -1)
            ])

        if isinstance(piece, Queen):
            straight_moves([
                (-1, 1),
                (-1, -1),
                (1, 1),
                (1, -1),
                (-1, 0),
                (1, 0),
                (0, 1),
                (0, -1)
            ])

        if isinstance(piece, King):
            king_moves()

    def _create(self):
        for row in range(ROWS):
            for col in range(COLS):
                self.squares[row][col] = Square(row, col)

    def _add_piece(self, color):
        row_pawn, row_other = (6, 7) if color == 'white' else (1, 0)

        # Pawns
        for col in range(COLS):
            self.squares[row_pawn][col] = Square(row_pawn, col, Pawn(color))

        # Knight
        self.squares[row_other][1] = Square(row_other, 1, Knight(color))
        self.squares[row_other][6] = Square(row_other, 6, Knight(color))


        # Bishop
        self.squares[row_other][2] = Square(row_other, 2, Bishop(color))
        self.squares[row_other][5] = Square(row_other, 5, Bishop(color))


        # Rook
        self.squares[row_other][0] = Square(row_other, 0, Rook(color))
        self.squares[row_other][7] = Square(row_other, 7, Rook(color))

        # Queen
        self.squares[row_other][3] = Square(row_other, 3, Queen(color))


        # King
        self.squares[row_other][4] = Square(row_other, 4, King(color))


