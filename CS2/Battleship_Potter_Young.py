'''
Name: Potter Young
Description: The game Battleship
Bugs: None known
Date: 11/30/26
Bonuses: Sound effects, singleplayer and multiplayer modes
Log: Version 1.0: 11/30/26
'''

import os
import random
import time
import playsound

def main():
    winner = -1                                                                 # Setting a variable to determine the winner later on
    p1_def_board = [[' ', ' ' , ' ', ' ', ' '],                                 # Setting a blank 5x5 board for the attack/defense of each player
                    [' ', ' ', ' ', ' ', ' '], 
                    [' ', ' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' ', ' ']]
    
    p1_atk_board = [[' ', ' ' , ' ', ' ', ' '],
                    [' ', ' ', ' ', ' ', ' '], 
                    [' ', ' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' ', ' ']]
    
    p2_def_board = [[' ', ' ' , ' ', ' ', ' '],
                    [' ', ' ', ' ', ' ', ' '], 
                    [' ', ' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' ', ' ']]
    
    p2_atk_board = [[' ', ' ' , ' ', ' ', ' '],
                    [' ', ' ', ' ', ' ', ' '], 
                    [' ', ' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' ', ' '],
                    [' ', ' ', ' ', ' ', ' ']]

    print('Which mode do you want to play?\n1. Singleplayer\n2. Multiplayer')   # Prompting the player to choose either singleplayer or multiplayer gamemodes
    while True:
        gm_choice = input('')
        if gm_choice == '1':                                                    # If the player chooses singleplayer
            print('Enter a name for player 1')                                  # Only prompt for one name
            while True:
                p1_name = input('')
                if p1_name == '':
                    print('Please enter a name')
                else:
                    break
            break
        elif gm_choice == '2':                                                  # If the playe chooses multiplayer
            print('Enter a name for player 1')                                  # Prompt for two names
            while True:
                p1_name = input('')
                if p1_name == '':
                    print('Please enter a name')
                else:
                    break
            print('Enter a name for player 2')
            while True:
                while True:
                    p2_name = input('')
                    if p2_name == '':
                        print('Please enter a name')
                    else:
                        break
                if p2_name.lower() == p1_name.lower():                          # Making sure the names aren't the same
                    print('Please enter a unique name')
                else:
                    break
            break
        else:
            print('Please enter 1 or 2')                                        # Making sure it's a valid choice

    while True:
        if os.name == 'nt': # Clearing the terminal
            os.system('cls')

        print_board(p2_atk_board)                                               # Printing a blank board as a template
        manual_place_dots(p1_def_board, 5)                                      # Prompting the player to place dots
        time.sleep(1)
        if os.name == 'nt':                                                     # Clearing the terminal
            os.system('cls')

        if gm_choice == '1':                                                    # If the player chose singleplayer
            place_dots(p2_def_board, 5)                                         # Automatically placing random dots
        elif gm_choice == '2':                                                  # If the player chose multiplayer
            print_board(p2_atk_board)                                           # Printing a blank board as a template
            manual_place_dots(p2_def_board, 5)                                  # Prompting the player to place dots
            input(f"Press enter to continue to {p1_name}'s turn")               # Adding a sort of "buffer" imbetween to prevent one player from accidentally seeing the other's board

        if os.name == 'nt':
            os.system('cls')

        for i in range(10):                                                     # For 10 total rounds
            print(f'{10-i} turns remaining!\n')                                 # Print remaining turn count
            player_turn(p1_def_board, p1_atk_board, p2_def_board, p1_name)      # Get player 1's actions for the turn
            if dots_remaining(p2_def_board) == 0:                               # Check if player 2 has no dots remaining
                winner = 1
                break
            if gm_choice == '1':                                                # If the player chose singleplayer
                ai_shot(p2_atk_board, p1_def_board)                             # Automatically shooting a random shot
            elif gm_choice == '2':                                              # If the player chose multiplayer
                print(f'{10-i} turns remaining!\n')
                player_turn(p2_def_board, p2_atk_board, p1_def_board, p2_name)
            if dots_remaining(p1_def_board) == 0:
                winner = 2
                break
        if os.name == 'nt':
            os.system('cls')
        if winner == 1:                                                         # Checking which player has won
            print(f'{p1_name} has won!')
            playsound.playsound('confetti.mp3')                                 # Playing a confetti sound effect
        elif winner == 2:
            print(f'{p2_name} has won!')
            playsound.playsound('confetti.mp3')
        else:
            print('Tie')

        print('Do you want to play again? (Y/N) ')                              # Prompting player to play again
        while True:
            pa_answer = input('').lower()
            if pa_answer == 'n':
                break
            elif pa_answer == 'y':
                break
            else:
                print('Please enter a valid input')
        if pa_answer == 'n':
            quit()
        elif pa_answer == 'y':                                                  # Clearing each board to restart the game with
            p1_def_board = clear_board()
            p2_def_board = clear_board()
            p1_atk_board = clear_board()
            p2_atk_board = clear_board()
            continue

def print_board(board):
    '''
    Description:
    Displays a board with proper formatting
    Args:
        board (str): the board to be printed
    Return:
        None
    '''
    print('  A   B   C   D   E')
    for row in range(4):
        print(f'{row+1} {board[row][0]} | {board[row][1]} | {board[row][2]} | {board[row][3]} | {board[row][4]}')
        print('  -----------------')
    print(f'5 {board[4][0]} | {board[4][1]} | {board[4][2]} | {board[4][3]} | {board[4][4]}')

def clear_board():
    '''
    Description:
    Clears each part of a board
    Args:
        None
    Return:
        String: the cleared board
    '''
    board = [[' ', ' ' , ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' '], 
            [' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ']]
    return board

def player_turn(pl_def_board, pl_atk_board, en_board, p_name):
    '''
    Description:
    Prompts the player for their action that turn
    Args:
        pl_def_board (str): the board of the player to display
        pl_atk_board (str): the board containing the info the player knows about their enemy's board
        en_board (str): the enemy's actual board
        p_name (str): the player's name
    Return:
        None
    '''
    hit = False
    print(f"{p_name}'s base:")
    print_board(pl_def_board)
    print('\n=====================\n')
    print('Fire here:')
    print_board(pl_atk_board)
    result = fire_shot(pl_atk_board, en_board)
    if result == True:                                          # Checking if the shot hit
        print('Hit!')
        playsound.playsound('boom.mp3')                         # Playing an explosion sound
        hit = True
    else:
        print('Miss!')
        hit = False
        time.sleep(.5)
    if os.name == 'nt':
        os.system('cls')
    input('Press enter to continue to the next players turn')   # The same "buffer" as before
    if os.name == 'nt':
        os.system('cls')
    if hit == True:
        print('Youve been hit!')

def place_dots(board, dot_amount, dot_symbol = 'O'):
    '''
    Description:
    Automatically fills in dots in a given board
    Args:
        board (str): the board to place the dots on
        dot_amount (int): the number of dots that will be placed
        dot_symbol (str): what the dot will be displayed as
    Return:
        None
    '''
    for i in range(dot_amount):
        while True:
            col_cord = random.randint(0,4)
            row_cord = random.randint(0,4)
            if board[row_cord][col_cord] == ' ':
                board[row_cord][col_cord] = dot_symbol
                break

def get_shot():
    '''
    Description:
    Prompts the player for coordinates to shoot at
    Args:
        None
    Return:
        Integer: the coordinates
    '''
    while True:
        shot_pos = input('').upper()
        if shot_pos == 'A1':
            return 0,0
        elif shot_pos == 'A2':
            return 1,0
        elif shot_pos == 'A3':
            return 2,0
        elif shot_pos == 'A4':
            return 3,0
        elif shot_pos == 'A5':
            return 4,0
        elif shot_pos == 'B1':
            return 0,1
        elif shot_pos == 'B2':
            return 1,1
        elif shot_pos == 'B3':
            return 2,1
        elif shot_pos == 'B4':
            return 3,1
        elif shot_pos == 'B5':
            return 4,1
        elif shot_pos == 'C1':
            return 0,2
        elif shot_pos == 'C2':
            return 1,2
        elif shot_pos == 'C3':
            return 2,2
        elif shot_pos == 'C4':
            return 3,2
        elif shot_pos == 'C5':
            return 4,2
        elif shot_pos == 'D1':
            return 0,3
        elif shot_pos == 'D2':
            return 1,3
        elif shot_pos == 'D3':
            return 2,3
        elif shot_pos == 'D4':
            return 3,3
        elif shot_pos == 'D5':
            return 4,3
        elif shot_pos == 'E1':
            return 0,4
        elif shot_pos == 'E2':
            return 1,4
        elif shot_pos == 'E3':
            return 2,4
        elif shot_pos == 'E4':
            return 3,4
        elif shot_pos == 'E5':
            return 4,4
        else:
            print('Invalid input')

def dots_remaining(board):
    '''
    Description:
    Checking the remaining amount of dots on a board
    Args:
        board (str): the board that will be checked
    Return:
        Integer: the number of remaning dots
    '''
    rem_dots = 0
    for row in range(5):
        for column in range(5):
            if board[row][column] == 'O':
                rem_dots += 1
    return rem_dots

def ai_shot(ai_board, en_board):
    '''
    Description:
    Automatically shoots a shot at a board
    Args:
        ai_board (str): the board of the bot that will be used to make sure it doesn't fire in the same spot
        en_board (str): the board of the enemy that it will be affecting
    Return:
        None
    '''
    while True:
        cords = random.randint(0,4), random.randint(0,4)
        if ai_board[cords[1]][cords[0]] == ' ':     # Checking if the random number is an open space
            break
    if en_board[cords[1]][cords[0]] == ' ':         # If the space is empty
        ai_board[cords[1]][cords[0]] = '-'          # Set the space to a "no hit" mark on the "attack board"
        return False
    else:                                           # If the space is full
        ai_board[cords[1]][cords[0]] = '✴︎'         # Set the space to a "hit" mark on the "attack board"
        en_board[cords[1]][cords[0]] = '✴︎'         # Set the space to a "hit" mark on the enemy's board
        return True

def fire_shot(pl_board, en_board):
    '''
    Description:
    Prompts the player for a place to shoots and shoots in that area
    Args:
        pl_board (str): the player's "attack board"
        en_board (str): the enemy's board
    Return:
        Boolean: If the shot hit or not
        Integer: If the shot hit an already shot at point
    '''
    print('Where do you want to shoot? (Use the correct format of A1-E5)')
    while True:
        cords = get_shot()
        cord_row = cords[0]
        cord_col = cords[1]
        if pl_board[cord_row][cord_col] == ' ': # Making sure the input hasn't already been fired at
            playsound.playsound('cannon.mp3')
            break
        else:
            print('That space has already been hit')
            continue
    if en_board[cord_row][cord_col] == ' ':     # If the space is empty
        pl_board[cord_row][cord_col] = '-'      # Set the space to a "no hit" mark on the "attack board" 
        return False
    else:                                       # If the space is full
        pl_board[cord_row][cord_col] = '✴︎'     # Set the space to a "hit" mark on the "attack board"
        en_board[cord_row][cord_col] = '✴︎'     # Set the space to a "hit" mark on the enemy's board
        return True

def manual_place_dots(board, dot_amount, dot_symbol = 'O'):
    '''
    Description:
    Prompts the user to place dots on a board
    Args:
        board (str): the board to place the dots on
        dot_amount (int): the number of dots that will be placed
        dot_symbol (str): what the dot will be displayed as
    Return:
        None
    '''
    print('Where do you want to place your dots? (Use the correct format of A1-E5)')
    for i in range(dot_amount):
        while True:
            cords = get_shot()
            cord_row = cords[0]
            cord_col = cords[1]
            playsound.playsound('capture.mp3')
            if board[cord_row][cord_col] == ' ':
                board[cord_row][cord_col] = dot_symbol
                print_board(board)
                break
            else:
                print('That position is full')

main()