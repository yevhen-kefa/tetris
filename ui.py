from fltk import *
from config import *
import os

def draw_game_zone():
    '''Create grid and border for the game area.'''
    x_center = 250
    y_center = 500
    
    x_offset = (WIDTH_WINDOW - x_center) // 2
    y_offset = (HEIGHT_WINDOW - y_center) // 2

    # Сітка
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            x1 = col * CELL_SIZE + x_offset
            y1 = row * CELL_SIZE + y_offset
            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE
            rectangle(x1, y1, x2, y2, COLOR_GRID_LINE, COLOR_GAME_BG)

    # Рамка
    ligne(x_offset, y_offset, x_offset, y_offset + y_center, COLOR_TEXT_MAIN, 2)
    ligne(x_offset + x_center + 2, y_offset, x_offset + x_center + 2, y_offset + y_center, COLOR_TEXT_MAIN, 2)
    ligne(x_offset, y_offset + y_center + 1, x_offset + x_center, y_offset + y_center + 1, COLOR_TEXT_MAIN, 2)

def draw_board(game_board):
    '''Draws all the blocks that have already fallen.'''
    x_offset = (WIDTH_WINDOW - 250) // 2
    y_offset = (HEIGHT_WINDOW - 500) // 2

    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            val = game_board[row][col]
            if val != 0 and val < len(SHAPE_COLORS):
                color = SHAPE_COLORS[val]
            else:
                color = SHAPE_COLORS[0]
                
            x1 = col * CELL_SIZE + x_offset
            y1 = row * CELL_SIZE + y_offset
            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE
            rectangle(x1, y1, x2, y2, COLOR_GRID_LINE, color)

def draw_figure(figure, x, y):
    '''Draws the falling figure.'''
    x_offset = (WIDTH_WINDOW - 250) // 2
    y_offset = (HEIGHT_WINDOW - 500) // 2
    
    for row in range(len(figure)):  
        for col in range(len(figure[row])):  
            if figure[row][col] != 0:
                x1 = (col + x) * CELL_SIZE + x_offset
                y1 = (row + y) * CELL_SIZE + y_offset
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE
                
                col_idx = figure[row][col]
                if col_idx >= len(SHAPE_COLORS): col_idx = 1
                rectangle(x1, y1, x2, y2, COLOR_GRID_LINE, SHAPE_COLORS[col_idx])

def clear_prev_figure(figure, x, y):
    """Draws the previous position of the figure with the background color."""
    x_offset = (WIDTH_WINDOW - 250) // 2
    y_offset = (HEIGHT_WINDOW - 500) // 2
    
    # Draw the cubes with background color
    for row in range(len(figure)):
        for col in range(len(figure[row])):
            if figure[row][col] != 0:
                x1 = (col + x) * CELL_SIZE + x_offset
                y1 = (row + y) * CELL_SIZE + y_offset
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE
                rectangle(x1, y1, x2, y2, COLOR_GRID_LINE, SHAPE_COLORS[0]) # BG Color

def display_hud(score, level):
    '''Displays the score and level.'''
    # Score
    care_x1 = WIDTH_WINDOW - 160
    care_y1 = HEIGHT_WINDOW // 8
    care_x2 = WIDTH_WINDOW - 40
    care_y2 = HEIGHT_WINDOW // 8 + 60
    score_x = (care_x2 + care_x1) // 2
    score_y = (care_y2 + care_y1) // 2  

    rectangle(care_x1, care_y1, care_x2, care_y2, COLOR_GRID_LINE, COLOR_GAME_BG)
    texte(score_x, score_y - 15, "Score", COLOR_TEXT_SEC, "center", police=FONT_NAME, taille=12)
    texte(score_x, score_y + 15, f"{score}", COLOR_TEXT_MAIN, "center", police=FONT_NAME, taille=14)

    # Level
    l_x1 = 40 
    l_y1 = HEIGHT_WINDOW // 8 
    l_x2 = 160
    l_y2 = HEIGHT_WINDOW // 8 + 60
    l_cx = (l_x2 + l_x1) // 2 
    l_cy = (l_y2 + l_y1) // 2  

    rectangle(l_x1, l_y1, l_x2, l_y2, COLOR_GRID_LINE, COLOR_GAME_BG)
    texte(l_cx, l_cy - 15, "Level", COLOR_TEXT_SEC, "center", police=FONT_NAME, taille=12)
    texte(l_cx, l_cy + 15, f"{level}", COLOR_TEXT_MAIN, "center", police=FONT_NAME, taille=14)

    # Short key hint
    texte(WIDTH_WINDOW // 8, 550, "p - pause", taille=10, couleur=COLOR_TEXT_SEC, police=FONT_NAME, ancrage="center")
    texte(WIDTH_WINDOW // 8, 570, "m - menu", taille=10, couleur=COLOR_TEXT_SEC, police=FONT_NAME, ancrage="center")

def show_pause_window():
    efface_tout()
    rectangle(0, 0, WIDTH_WINDOW - 1, HEIGHT_WINDOW - 1, COLOR_BACKGROUND, COLOR_BACKGROUND)
    texte(WIDTH_WINDOW // 2, HEIGHT_WINDOW // 2 - 20, "PAUSE", taille=20, couleur=COLOR_TEXT_MAIN, police=FONT_NAME, ancrage="center")
    texte(WIDTH_WINDOW // 2, HEIGHT_WINDOW // 2 + 20, "Press 'p' to resume", taille=16, couleur=COLOR_TEXT_SEC, police=FONT_NAME, ancrage="center")
    mise_a_jour()

def main_menu_ui(has_save):
    efface_tout()
    rectangle(0, 0, WIDTH_WINDOW - 1, HEIGHT_WINDOW - 1, COLOR_BACKGROUND, COLOR_BACKGROUND)
    texte(300, 60, "Tetris", taille=30, couleur=COLOR_TEXT_MAIN, police=FONT_NAME, ancrage='center')

    x1, x2 = 200, 400
    y1 = 140
    
    # Coordinates dictionary to return
    coords = {}
    
    # Play
    coords['play'] = (x1, y1, x2, y1 + 60)
    rectangle(*coords['play'], COLOR_BTN_PLAY, COLOR_BTN_PLAY)
    texte(300, y1 + 30, "Play", taille=14, couleur=COLOR_BTN_TEXT, police=FONT_NAME, ancrage='center')
    
    # Continue
    if has_save:
        coords['cont'] = (x1, y1 + 90, x2, y1 + 150)
        rectangle(*coords['cont'], COLOR_BTN_CONT, COLOR_BTN_CONT)
        texte(300, y1 + 120, "Continue", taille=14, couleur=COLOR_BTN_TEXT, police=FONT_NAME, ancrage='center')
    
    # Exit
    coords['exit'] = (x1, y1 + 180, x2, y1 + 240)
    rectangle(*coords['exit'], COLOR_BTN_EXIT, COLOR_BTN_EXIT)
    texte(300, y1 + 210, "Exit", taille=14, couleur=COLOR_BTN_TEXT, police=FONT_NAME, ancrage='center')
    
    mise_a_jour()
    return coords

def mode_menu_ui():
    efface_tout()
    rectangle(0, 0, WIDTH_WINDOW - 1, HEIGHT_WINDOW - 1, COLOR_BACKGROUND, COLOR_BACKGROUND)
    texte(300, 100, "Select Mode", taille=20, couleur=COLOR_TEXT_MAIN, police=FONT_NAME, ancrage="center")

    coords = {}
    coords['classic'] = (200, 180, 400, 240)
    coords['bonus'] = (200, 270, 400, 330)

    rectangle(*coords['classic'], COLOR_BTN_PLAY, COLOR_BTN_PLAY)
    texte(300, 210, "Classic", taille=14, couleur=COLOR_BTN_TEXT, police=FONT_NAME, ancrage="center")
    
    rectangle(*coords['bonus'], COLOR_BTN_CONT, COLOR_BTN_CONT)
    texte(300, 300, "Bonus", taille=14, couleur=COLOR_BTN_TEXT, police=FONT_NAME, ancrage="center")

    mise_a_jour()
    return coords

def draw_pause_menu():
    """
    Draws the pause menu overlay with Resume, Save, and Exit buttons.
    Returns a dictionary with button coordinates.
    """
    # 1. Draw a semi-transparent-like background (solid dark in FLTK)
    # We redraw the background to cover the game temporarily
    rectangle(0, 0, WIDTH_WINDOW - 1, HEIGHT_WINDOW - 1, COLOR_BACKGROUND, COLOR_BACKGROUND)
    
    # 2. Draw Title
    texte(WIDTH_WINDOW // 2, 150, "PAUSED", taille=30, couleur=COLOR_TEXT_MAIN, police=FONT_NAME, ancrage="center")

    # 3. Define Button Coordinates
    # Center x is 300. Button width 200. x1 = 200, x2 = 400.
    x1, x2 = 200, 400
    y_start = 220
    btn_height = 50
    gap = 20

    coords = {}

    # --- Resume Button ---
    y1 = y_start
    y2 = y1 + btn_height
    coords['resume'] = (x1, y1, x2, y2)
    rectangle(x1, y1, x2, y2, COLOR_BTN_PLAY, COLOR_BTN_PLAY)
    texte((x1+x2)//2, (y1+y2)//2, "Resume", taille=14, couleur=COLOR_BTN_TEXT, police=FONT_NAME, ancrage="center")

    # --- Save Button ---
    y1 = y2 + gap
    y2 = y1 + btn_height
    coords['save'] = (x1, y1, x2, y2)
    rectangle(x1, y1, x2, y2, COLOR_BTN_CONT, COLOR_BTN_CONT)
    texte((x1+x2)//2, (y1+y2)//2, "Save Game", taille=14, couleur=COLOR_BTN_TEXT, police=FONT_NAME, ancrage="center")

    # --- Exit Button ---
    y1 = y2 + gap
    y2 = y1 + btn_height
    coords['exit_m'] = (x1, y1, x2, y2)
    rectangle(x1, y1, x2, y2, COLOR_BTN_EXIT, COLOR_BTN_EXIT)
    texte((x1+x2)//2, (y1+y2)//2, "Exit to Menu", taille=12, couleur=COLOR_BTN_TEXT, police=FONT_NAME, ancrage="center")

    mise_a_jour()
    return coords