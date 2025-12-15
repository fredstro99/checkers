"""
Author(s): Fred Strozenberg
Creation Date: December 9th, 2025

Test cases for checkers' functions!
"""
import checkers

def test_win_cond():
    checkers.board_list = [['-','R','-','R'],['-','-','-','-'],['-','-','-','-'],['B','-','B','-']]
    expected = False
    result = checkers.win_cond()
    assert expected == result

    checkers.board_list = [['-','-','-','-'],['-','-','K','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-']]
    expected = True
    result = checkers.win_cond()
    assert expected == result

    checkers.board_list = [['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','Q','-','-'],['-','-','-','-']]
    expected = True
    result = checkers.win_cond()
    assert expected == result

    print('win_cond tests passed')

def test_move_piece():
    checkers.board_side_length = 4
    checkers.board_list = [['-','R','-','R'],['-','-','-','-'],['-','-','-','-'],['B','-','B','-']]
    piece = (3,0)
    expected = (2,1)
    result = checkers.move_piece(piece, choice=1)
    assert expected == result

    checkers.board_side_length = 6
    checkers.board_list = [['-','-','-','-'],['-','-','K','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-']]
    piece = (1,2)
    expected = (0,3)
    result = checkers.move_piece(piece, choice=2)
    assert expected == result

    checkers.board_side_length = 8
    checkers.board_list = [['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','Q','-','-'],['-','-','-','-']]
    piece = (6,1)
    expected = (7,2)
    result = checkers.move_piece(piece, choice=2)
    assert expected == result

    print('move_piece tests passed')

def test_board_show():
    # pasting in the string that was the board didn't work so i made this work around to make sure the pieces were in the correct spots
    checkers.board_side_length = 4
    checkers.board_list = [['-','R','-','R'],['-','-','-','-'],['-','-','-','-'],['B','-','B','-']]
    result = checkers.board_show(4)
    assert '0 | - | R | - | R |' in result
    assert '3 | B | - | B | - |' in result

    checkers.board_side_length = 6
    checkers.board_list = [['-','-','-','-'],['-','-','K','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-']]
    result = checkers.board_show(4)
    assert '1 | - | - | K | - |' in result
    assert '5 | - | - | - | - |' in result

    checkers.board_side_length = 8
    checkers.board_list = [['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','-','-','-'],['-','Q','-','-'],['-','-','-','-']]
    result = checkers.board_show(4)
    assert '6 | - | Q | - | - |' in result
    assert '4 | - | - | - | - |' in result

    print('board_show tests passed')

def test_board_builder():
    checkers.board_side_length = 4
    checkers.board_builder(4)
    assert checkers.board_list[0] == ['-','R','-','R']
    assert checkers.board_list[3] == ['B','-','B','-']

    checkers.board_side_length = 6
    checkers.board_builder(6)
    assert checkers.board_list[1] == ['R','-','R','-','R','-']
    assert checkers.board_list[4] == ['-','B','-','B','-','B']

    checkers.board_side_length = 8
    checkers.board_builder(8)
    assert checkers.board_list[1] == ['R','-','R','-','R','-','R','-']
    assert checkers.board_list[7] == ['B','-','B','-','B','-','B','-']

    print('board_builder tests passed')

def test_all():
    test_win_cond()
    test_move_piece()
    test_board_show()
    test_board_builder()

    print('All tests passed!')


if __name__ == "__main__":
    test_all()
