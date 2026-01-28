# main.py
import os
import sys
import json
import time
import random
from fltk import *

# Import our modules
from config import *
import ui
import utils
import game_logic
import pyglet
import os


def load_custom_fonts():
    font_path = os.path.join(os.path.dirname(__file__), 'fonts', 'PressStart2P-Regular.ttf')
    
    if not os.path.exists(font_path):
        print(f"Warning: Font file not found at {font_path}")
        return

    try:
        pyglet.font.add_file(font_path)
        print(f"Font loaded: {font_path}")
    except Exception as e:
        print(f"Error loading font: {e}")

# Завантажуємо шрифт відразу
load_custom_fonts()

# --- Global State ---
game_state = {
    "board": [[0] * BOARD_COLS for _ in range(BOARD_ROWS)],
    "score": 0,
    "level": 1,
    "figure": None,
    "fig_x": 0,
    "fig_y": 0,
    "color": 0,
    "drop_interval": 0.7,
    "pourri_cooldown": 15
}

# Config variables
tri_fig = {}
figures_list = []
exit_to_menu = False
paused = False
bon_mode = False

def init_shapes(is_bonus):
    global tri_fig, figures_list
    filename = "polyominos2.txt" if is_bonus else "polyominos.txt"
    raw_shapes = utils.lire_polys(filename)
    
    tri_fig = {f'f{i+1}': mat for i, mat in enumerate(raw_shapes)}
    figures_list = [f'f{i+1}' for i in range(len(tri_fig))]

def save_game():
    data = {
        "game_board": game_state["board"],
        "current_figure": game_state["figure"],
        "figure_x": game_state["fig_x"],
        "figure_y": game_state["fig_y"],
        "current_color": game_state["color"],
        "score": game_state["score"],
        "level": game_state["level"]
    }
    with open("save_game.json", "w") as file:
        json.dump(data, file)

def load_game():
    global game_state
    try:
        with open("save_game.json", "r") as file:
            data = json.load(file)
            game_state["board"] = data["game_board"]
            game_state["figure"] = data["current_figure"]
            game_state["fig_x"] = data["figure_x"]
            game_state["fig_y"] = data["figure_y"]
            game_state["color"] = data["current_color"]
            game_state["score"] = data["score"]
            game_state["level"] = data["level"]
        return True
    except (FileNotFoundError, KeyError):
        return False
    

def run_pause_menu_logic():
    """
    Handles the interaction inside the pause menu.
    """
    buttons = ui.draw_pause_menu()
    
    while True:
        mise_a_jour()
        ev = donne_ev()
        
        if ev:
            EventType = type_ev(ev)
            
            if EventType == 'ClicGauche':
                x, y = abscisse(ev), ordonnee(ev)
                print(f"CLICK: {x}, {y}") 
                
                # Resume
                bx1, by1, bx2, by2 = buttons['resume']
                if bx1 <= x <= bx2 and by1 <= y <= by2:
                    return "resume"

                # Save
                bx1, by1, bx2, by2 = buttons['save']
                if bx1 <= x <= bx2 and by1 <= y <= by2:
                    save_game()
                    return "resume" 
                
                # Exit
                bx1, by1, bx2, by2 = buttons['exit_m']
                if bx1 <= x <= bx2 and by1 <= y <= by2:
                    return "exit_m"

            elif EventType == 'Touche':
                key = touche(ev)
                print(f"KEY: {key}")
                
                if key == 'p' or key == 'r':  # Resume
                    return "resume"
                elif key == 's':              # Save
                    save_game()
                    return "resume"
                elif key == 'e' or key == 'q': # Exit
                    exit_to_menu = True
                    return "exit_m"
        
        time.sleep(0.01)


def handle_input():
    global paused, exit_to_menu
    ev = donne_ev()
    if ev is None: return

    key = touche(ev)
    
    if key == 'p':
        action = run_pause_menu_logic()
        
        if action == "exit_m":
            exit_to_menu = True
            return 
        elif action == "resume":
            efface_tout()
            rectangle(0, 0, WIDTH_WINDOW-1, HEIGHT_WINDOW-1, COLOR_BACKGROUND, COLOR_BACKGROUND)
            ui.draw_game_zone()
            ui.draw_board(game_state["board"])
            ui.draw_figure(game_state["figure"], game_state["fig_x"], game_state["fig_y"])
            return
    if not exit_to_menu:
        fig = game_state["figure"]
        # Save current position
        fx, fy = game_state["fig_x"], game_state["fig_y"]
        board = game_state["board"]

        moved = False 

        if key == 'Left':
            if not game_logic.is_collision(fig, fx - 1, fy, board):
                ui.clear_prev_figure(fig, fx, fy) # 1. Clears old position
                game_state["fig_x"] -= 1          # 2. Update coords
                moved = True

        elif key == 'Right':
            if not game_logic.is_collision(fig, fx + 1, fy, board):
                ui.clear_prev_figure(fig, fx, fy) # 1. Clears old position
                game_state["fig_x"] += 1          # 2. Update coords
                moved = True

        elif key == 'Down':
            if not game_logic.is_collision(fig, fx, fy + 1, board):
                ui.clear_prev_figure(fig, fx, fy) # 1. Clears old position
                game_state["fig_y"] += 1          # 2. Update coords
                moved = True

        elif key == 'Up':
            # Clears old figure before rotation
            ui.clear_prev_figure(fig, fx, fy)
            utils.rotate_matrix(fig)
            
            # Check collision after rotation
            if game_logic.is_collision(fig, fx, fy, board):
                # Wall kick attempts
                if not game_logic.is_collision(fig, fx - 1, fy, board):
                    game_state["fig_x"] -= 1
                elif not game_logic.is_collision(fig, fx + 1, fy, board):
                    game_state["fig_x"] += 1
                else:
                    # If not successful - rotate back (3 rotations = -90 degrees)
                    for _ in range(3): utils.rotate_matrix(fig)
            
            # Check screen boundaries
            if game_state["fig_x"] + len(fig[0]) > BOARD_COLS:
                game_state["fig_x"] = BOARD_COLS - len(fig[0])
            if game_state["fig_x"] < 0: 
                game_state["fig_x"] = 0
            
            moved = True

        elif key == 'm':
            exit_to_menu = True
            return # Stop processing()

        if moved:
            ui.draw_figure(game_state["figure"], game_state["fig_x"], game_state["fig_y"])

def game_loop():
    global exit_to_menu, paused
    
    # Initialize UI
    efface_tout()
    rectangle(0, 0, WIDTH_WINDOW - 1, HEIGHT_WINDOW - 1, COLOR_BACKGROUND, COLOR_BACKGROUND)
    ui.draw_game_zone()
    ui.draw_board(game_state["board"])

    last_drop = time.time()
    pourri_timer = time.time()
    
    # Spawn first figure if none
    if game_state["figure"] is None:
        spawn_figure()

    while not exit_to_menu:
        handle_input()
        
        if paused:
            time.sleep(0.1)
            continue
        
        ui.display_hud(game_state["score"], game_state["level"])

        # Rotting mechanic (Pourrissement)
        if bon_mode and (time.time() - pourri_timer >= game_state["pourri_cooldown"]):
            blocks = [(r, c) for r in range(BOARD_ROWS) for c in range(BOARD_COLS) if game_state["board"][r][c] != 0]
            if blocks:
                r, c = blocks[random.randrange(len(blocks))]
                game_state["board"][r][c] = 0
                ui.draw_board(game_state["board"])
            pourri_timer = time.time()
            
        # Drop Logic
        if time.time() - last_drop >= game_state["drop_interval"]:
            if not drop_step():
                # Figure landed
                cleared = game_logic.clear_rows(game_state["board"])
                if cleared > 0:
                    pts = game_logic.calculate_points(cleared, game_state["level"])
                    game_state["score"] += pts
                    update_difficulty()
                
                ui.draw_board(game_state["board"])
                spawn_figure()
                
                # Game Over check
                if game_logic.is_collision(game_state["figure"], game_state["fig_x"], game_state["fig_y"], game_state["board"]):
                    if not bon_mode: # Classic mode death
                        print("Game Over")
                        break 
            
            last_drop = time.time()
        
        mise_a_jour()
        time.sleep(0.01)

def spawn_figure():
    color_idx = random.randrange(1, len(SHAPE_COLORS))
    fig_key = figures_list[random.randrange(len(figures_list))]
    
    game_state["figure"] = utils.new_fig(tri_fig[fig_key], color_idx)
    game_state["color"] = color_idx
    game_state["fig_x"] = 3
    game_state["fig_y"] = 0

def drop_step():
    """Returns True if figure moved down, False if landed."""
    fig = game_state["figure"]
    fx, fy = game_state["fig_x"], game_state["fig_y"]
    
    ui.clear_prev_figure(fig, fx, fy)
    
    # Check next pos
    if game_logic.is_collision(fig, fx, fy + 1, game_state["board"]):
        # Landed -> Lock it
        ui.draw_figure(fig, fx, fy) # Draw one last time
        for r in range(len(fig)):
            for c in range(len(fig[r])):
                if fig[r][c] != 0:
                    game_state["board"][r + fy][c + fx] = fig[r][c]
        return False
    
    # Move down
    game_state["fig_y"] += 1
    ui.draw_figure(fig, fx, game_state["fig_y"])
    return True

def update_difficulty():
    score = game_state["score"]
    if score >= 1000: game_state["level"] = 4; game_state["drop_interval"] = 0.1
    elif score >= 500: game_state["level"] = 3; game_state["drop_interval"] = 0.3
    elif score >= 250: game_state["level"] = 2; game_state["drop_interval"] = 0.5

def run_menu():
    global exit_to_menu, bon_mode
    cree_fenetre(WIDTH_WINDOW, HEIGHT_WINDOW)
    
    try:
        police(FONT_NAME)
    except:
        pass

    while True:
        exit_to_menu = False
        has_save = os.path.exists("save_game.json")
        buttons = ui.main_menu_ui(has_save)
        
        x, y = attend_clic_gauche()
        # Check Play
        bx1, by1, bx2, by2 = buttons['play']
        if bx1 <= x <= bx2 and by1 <= y <= by2:
            # Mode Select
            m_buttons = ui.mode_menu_ui()
            mx, my = attend_clic_gauche()
            
            c_coords = m_buttons['classic']
            b_coords = m_buttons['bonus']
            
            if c_coords[0] <= mx <= c_coords[2] and c_coords[1] <= my <= c_coords[3]:
                bon_mode = False
            elif b_coords[0] <= mx <= b_coords[2] and b_coords[1] <= my <= b_coords[3]:
                bon_mode = True
            
            # Reset state
            game_state["board"] = [[0]*BOARD_COLS for _ in range(BOARD_ROWS)]
            game_state["score"] = 0
            game_state["level"] = 1
            game_state["figure"] = None
            
            init_shapes(bon_mode)
            game_loop()

        # Check Continue
        if has_save and 'cont' in buttons:
            bx1, by1, bx2, by2 = buttons['cont']
            if bx1 <= x <= bx2 and by1 <= y <= by2:
                if load_game():
                    init_shapes(bon_mode) # Reload shapes (defaulting classic if unknown)
                    game_loop()
        
        # Check Exit
        if 'exit' in buttons:
            bx1, by1, bx2, by2 = buttons['exit']
            if bx1 <= x <= bx2 and by1 <= y <= by2:
                ferme_fenetre()
                os._exit(0)

if __name__ == "__main__":
    run_menu()