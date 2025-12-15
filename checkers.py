"""
Author(s): Fred Strozenberg
Creation Date: December 9th, 2025

A game of Checkers that starts with Black and can be
played in a board size of 4x4, 6x6, or 8x8!!!
"""

board_side_length = 0
board_list = []
color = 'Black'
turn = True #true = black's turn, false = red's turn
color = 'Black'
if turn:
    color = 'Black'
else:
    color = 'Red'

def board_show(size):
    dashes = ' '*2 + '-' * (size * 4 + 1) #dashes to create top of the board
    board = ''
    index = 0
    for n in board_list:
        board += dashes + '\n'
        board += f"{index} | {" | ".join(n)} |\n"
        index += 1
    board += dashes + '\n'
    board += '  '
    for n in range(board_side_length):
        board += '  '+ str(n)+' '
    return board

def board_builder(size):
    board_list.clear()
    for n in range(size): #need to add -,R,-,R in each list for the length (board_size_length)
        board_list.append([])
        if n == int(size/2) or n == int(size/2-1): #makes 2 middle rows empty
            for collumn in range(size):
                board_list[n].append('-')
        if n < int(size/2) and n%2 == 0: #adds pieces for every other row from the top to the middle (even)
            while len(board_list[n]) < size:
                board_list[n].append('-')
                board_list[n].append('R')
        if n < int(size/2) and n%2 != 0: #adds pieces for every other row from the top to the middle (odd)
            while len(board_list[n]) < size:
                board_list[n].append('R')
                board_list[n].append('-')
        if n > int(size/2-1) and n%2 == 0: #adds pieces for every other row from the bottom to the middle (even)
            while len(board_list[n]) < size:
                board_list[n].append('-')
                board_list[n].append('B')
        if n > int(size/2-1) and n%2 != 0: #adds pieces for every other row from the bottom to the middle (odd)
            while len(board_list[n]) < size:
                board_list[n].append('B')
                board_list[n].append('-')
    return board_show(size)


def choose_a_piece(board):
    options = []
    coords = []
    b_count = 1
    r_count = 1
    row_num = -1
    collumn_num = -1
    for row in board_list:
        row_num += 1
        for square in row:
            collumn_num += 1
            if (square == 'B' or square == 'K') and color == 'Black':
                    options.append(f'{b_count} (row:{row_num}, collumn:{collumn_num})')
                    coords.append((row_num, collumn_num))
                    b_count += 1
            elif (square == 'R' or square == 'Q') and color == 'Red':
                options.append(f'{r_count} (row:{row_num}, collumn:{collumn_num})')
                coords.append((row_num, collumn_num))
                r_count += 1
        collumn_num = -1
    while True:
        try:
            choice = int(input(f"{color}'s Turn, choose a piece from the following (e.g. 1):\n{options}\nChoice: ")) - 1 #-1 to match indicies as python lists start with 0
            return coords[choice]
        except (IndexError, ValueError):
            print("\nInvalid choice. Please try again.\n")

def move_piece(piece, choice=None): #added choice so that I can implement an input in test cases
    options = []
    row = piece[0]
    col = piece[1]
    index = 1
    place = 0
    row_minus = row - 1
    row_plus = row + 1
    col_minus = col - 1
    col_plus = col +1
    if board_list[row][col] == 'B' or board_list[row][col] == 'K': #means its black's turn
        if row_minus >= 0 and col_minus >= 0: #diagonal up to the left
            if board_list[row_minus][col_minus] == '-':
                options.append((row_minus, col_minus, None))
                index += 1
            elif board_list[row_minus][col_minus] == 'R' or board_list[row_minus][col_minus] == 'Q':
                if row_minus-1 >= 0 and col_minus-1 >= 0:
                    if board_list[row_minus-1][col_minus-1] == '-':
                        options.append(((row_minus-1, col_minus-1), (row_minus, col_minus)))
                        index += 1
        if row_minus >= 0 and col_plus < board_side_length: #diagonal up to the right
            if board_list[row_minus][col_plus] == '-':
                options.append((row_minus, col_plus, None))
                index += 1
            elif board_list[row_minus][col_plus] == 'R' or board_list[row_minus][col_plus] == 'Q':
                if row_minus-1 >= 0 and col_plus+1 < board_side_length:
                    if board_list[row_minus-1][col_plus+1] == '-':
                        options.append(((row_minus-1, col_plus+1), (row_minus, col_plus)))
                        index += 1

    if board_list[row][col] == 'K':
        if row_plus < board_side_length and col_minus >= 0:
            if board_list[row_plus][col_minus] == '-':
                options.append((row_plus, col_minus, None))
                index += 1
            elif board_list[row_plus][col_minus] == 'R' or board_list[row_plus][col_minus] == 'Q':
                if row_plus+1 < board_side_length and col_minus-1 >= 0:
                    if board_list[row_plus+1][col_minus-1] == '-':
                        options.append(((row_plus+1, col_minus-1), (row_plus, col_minus)))
                        index += 1

        if row_plus < board_side_length and col_plus < board_side_length:
            if board_list[row_plus][col_plus] == '-':
                options.append((row_plus, col_plus, None))
                index += 1
            elif board_list[row_plus][col_plus] == 'R' or board_list[row_plus][col_plus] == 'Q':
                if row_plus+1 < board_side_length and col_plus+1 < board_side_length:
                    if board_list[row_plus+1][col_plus+1] == '-':
                        options.append(((row_plus+1, col_plus+1), (row_plus, col_plus)))
                        index += 1

    if board_list[row][col] == 'R' or board_list[row][col] == 'Q':
        if row_plus < board_side_length and col_minus >= 0:  # down left
            if board_list[row_plus][col_minus] == '-':
                options.append((row_plus, col_minus, None))
                index += 1
            elif board_list[row_plus][col_minus] == 'B' or board_list[row_plus][col_minus] == 'K':
                if row_plus+1 < board_side_length and col_minus-1 >= 0:
                    if board_list[row_plus+1][col_minus-1] == '-':
                        options.append(((row_plus+1, col_minus-1), (row_plus, col_minus)))
                        index += 1
        if row_plus < board_side_length and col_plus < board_side_length:  # down right
            if board_list[row_plus][col_plus] == '-':
                options.append((row_plus, col_plus, None))
                index += 1
            elif board_list[row_plus][col_plus] == 'B' or board_list[row_plus][col_plus] == 'K':
                if row_plus+1 < board_side_length and col_plus+1 < board_side_length:
                    if board_list[row_plus+1][col_plus+1] == '-':
                        options.append(((row_plus+1, col_plus+1), (row_plus, col_plus)))
                        index += 1

    if board_list[row][col] == 'Q':
        if row_minus >= 0 and col_minus >= 0:
            if board_list[row_minus][col_minus] == '-':
                options.append((row_minus, col_minus, None))
                index += 1
            elif board_list[row_minus][col_minus] == 'B' or board_list[row_minus][col_minus] == 'K':
                if row_minus-1 >= 0 and col_minus-1 >= 0:
                    if board_list[row_minus-1][col_minus-1] == '-':
                        options.append(((row_minus-1, col_minus-1), (row_minus, col_minus)))
                        index += 1

        if row_minus >= 0 and col_plus < board_side_length:
            if board_list[row_minus][col_plus] == '-':
                options.append((row_minus, col_plus, None))
                index += 1
            elif board_list[row_minus][col_plus] == 'B' or board_list[row_minus][col_plus] == 'K':
                if row_minus-1 >= 0 and col_plus+1 < board_side_length:
                    if board_list[row_minus-1][col_plus+1] == '-':
                        options.append(((row_minus-1, col_plus+1), (row_minus, col_plus)))
                        index += 1

    if options == []:
        return None

    while True:
        display = []
        index = 1
        for coord in options:
            display.append(f"{index} {coord}")
            index += 1
        try:
            if choice == None:
                num = int(input(f"Select a move to make (Available Moves: {display}):\nChoice: ")) - 1 #-1 to match indicies as python lists start with 0
            else:
                num = choice - 1
            new_square = options[num]
            current_piece = board_list[row][col]
            #actually applying the move to the board and changing the '-'s, etc.
            if len(new_square) == 3 and new_square[2] == None:
                new_row = new_square[0]
                new_col = new_square[1]
            else:
                new_row = new_square[0][0]
                new_col = new_square[0][1]
                captured_row = new_square[1][0]
                captured_col = new_square[1][1]
                board_list[captured_row][captured_col] = '-'
            board_list[new_row][new_col] = current_piece
            board_list[row][col] = '-'

            if current_piece == 'B' and new_row == 0:
                board_list[new_row][new_col] = 'K'
            if current_piece == 'R' and new_row == board_side_length - 1:
                board_list[new_row][new_col] = 'Q'

            return (new_row, new_col)

        except (IndexError, ValueError):
            print("\nInvalid choice. Please try again.\n")

def win_cond():
    black_count = 0
    red_count = 0
    for row in board_list:
        black_count += row.count('B') + row.count('K')
        red_count += row.count('R') + row.count('Q')
    if red_count == 0:
        print("Game Over! Black wins!\n")
        return True
    if black_count == 0:
        print("Game Over! Red wins!\n")
        return True
    return False

def run_checkers():
    global turn
    global color
    while True:
        if turn:
            color = 'Black'
        else:
            color = 'Red'

        if move_piece(choose_a_piece(final_board)) is None:
            print("No moves available for that piece. Pick another piece.")
            continue
        print(board_show(board_side_length))

        if win_cond():
            break

        turn = not turn

if __name__ == "__main__":
    board_side_length = int(input('How big would you like the sides of the board to be, 4, 6, or 8? '))
    final_board = board_builder(board_side_length)
    print(final_board)
    run_checkers()
