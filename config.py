# --- DESIGN CONFIGURATION (DARK MODE) ---
COLOR_BACKGROUND = "#1E1E2E"      # Main Window Background
COLOR_GAME_BG    = "#11111B"      # Game Board Background
COLOR_GRID_LINE  = "#313244"      # Grid Lines
COLOR_TEXT_MAIN  = "#FFFFFF"      # Main Text
COLOR_TEXT_SEC   = "#CDD6F4"      # Secondary Text

# Button Colors
COLOR_BTN_PLAY   = "#89B4FA"
COLOR_BTN_EXIT   = "#F38BA8"
COLOR_BTN_CONT   = "#A6E3A1"
COLOR_BTN_TEXT   = "#1E1E2E"

# Shape Palette
SHAPE_COLORS = [
    COLOR_GAME_BG,  # 0: Empty
    "#F38BA8",      # 1: Red
    "#89B4FA",      # 2: Blue
    "#F9E2AF",      # 3: Yellow
    "#A6E3A1",      # 4: Green
    "#94E2D5",      # 5: Cyan
    "#CBA6F7",      # 6: Purple
    "#FAB387"       # 7: Orange
]

# Window Settings
WIDTH_WINDOW = 600
HEIGHT_WINDOW = 600

# Game Settings
BOARD_COLS = 10
BOARD_ROWS = 20

# Calculation of cell size
# (Width of game zone is 250px inside a 600px window)
GAME_ZONE_WIDTH = 250
CELL_SIZE = GAME_ZONE_WIDTH // BOARD_COLS

#FONTS
FONT_NAME = "Press Start 2P"