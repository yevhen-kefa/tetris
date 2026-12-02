# Polyominoes (Tetris Clone)

A Python-based implementation of the classic Tetris game (Polyominoes), developed as a **university pair project**.

The core requirement of this project was to understand and utilize the **`fltk`** library (a simplified educational wrapper around `tkinter`) for all graphics and user interactions.

## 🎮 Features

* **Classic & Bonus Modes:** Play standard Tetris or a "Bonus" mode with unique shapes and mechanics.
* **"Pourrissement" Mechanic:** In Bonus mode, blocks randomly decay/disappear over time, adding a layer of strategy.
* **Modern Dark UI:** A custom color palette designed for visual comfort (`#1E1E2E` background style).
* **Save & Load System:** Resume your progress anytime using the JSON-based save system.
* **Pause Menu:** Interactive pause menu with Resume, Save, and Exit options.
* **Custom Fonts:** Integration of retro pixel fonts via `pyglet`.

## 📂 Project Structure

| File | Description |
| :--- | :--- |
| `main.py` | The entry point. Handles the main game loop, input handling, and state management. |
| `fltk.py` | The required educational graphics library (wrapper for `tkinter`). |
| `ui.py` | Handles all rendering (drawing the board, menu, buttons, and HUD). |
| `game_logic.py` | Contains core mechanics: collision detection, line clearing, and scoring. |
| `utils.py` | Helper functions for loading shapes from files and matrix manipulation. |
| `config.py` | Configuration file containing colors, dimensions, and constants. |
| `polyominos.txt` | Data file defining shapes for the Classic mode. |
| `polyominos2.txt` | Data file defining shapes for the Bonus mode. |
| `fonts/` | Directory containing the pixel font (`PressStart2P-Regular.ttf`). |



## 🚀 How to Run

### Prerequisites
You need **Python 3.x** installed.

While `fltk` is included in the project files, this project uses **`pyglet`** to load custom fonts without requiring system-wide installation.

1.  **Install Dependencies:**
    ```bash
    pip install pyglet
    ```
    or
     ```bash
    sudo apt install python3-pyglet
    ```


2.  **Run the Game:**
    Navigate to the project directory and run:
    ```bash
    python main.py
    ```

## 🕹Controls

* **Arrow Keys (← / →):** Move figure left or right.
* **Arrow Up (↑):** Rotate figure.
* **Arrow Down (↓):** Accelerate drop (Soft Drop).
* **P:** Pause game.
* **M:** Return to Main Menu.
* **S:** Quick Save.

## 👥 Authors

This project was created as a university coursework assignment to demonstrate proficiency in Python programming and algorithm implementation using the `fltk` library.



---
*Note: This project is for educational purposes.*
