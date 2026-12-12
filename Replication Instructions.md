# Replication Instructions

## What this document is about

This document explains how to set up and run ELSEWHERE from scratch on another computer. It was written and tested on the environment described below.

## Operating System and Hardware

I developed and tested the project on a Windows 11 (64-bit) computer. The system information is listed below.

| Item | Details |
|---|---|
| Operating System | Windows 11 (64-bit), version 26H2, build 26300 |
| CPU | Intel 64-bit, 16 logical processors |
| Memory | 32 GB RAM |
| Display Resolution | 1707 × 1067 (as reported by Tkinter) |
| Development Environment | Visual Studio Code |

## Required Software and Libraries

The project uses Python and several libraries. Their versions and main purposes are listed below.

| Software / Library | Version | Purpose |
|---|---|---|
| Python | 3.14.6 (Anaconda) | Runs the program |
| Tkinter | Included with Python | Creates the game window and handles user clicks |
| Pillow | 12.3.0 | Loads, resizes, and displays images |
| pygame-ce | 2.5.8 | Plays background music and sound effects (optional) |

## Installing the Required Libraries

The project uses a `requirements.txt` file to list the libraries needed to run the game.

**requirements.txt:**

```
Pillow==12.3.0
pygame-ce==2.5.8
```

- Pillow is required. The game needs it to load and display images. Without Pillow, the game cannot start.
- pygame-ce is optional. The game can still run without it, but background music and sound effects will not work.
- Tkinter is included with the standard Windows Python installer, so it usually does not need to be installed separately. (on some Linux systems, install it separately, e.g. `sudo apt install python3-tk`).

## Installation Steps

All commands below are for **Windows PowerShell**.

1. Download and install Python 3.14 (64-bit) from [the official Python website](https://www.python.org/downloads/). During installation, make sure to check Add Python to PATH.
2. Download and unzip the project, or clone the repository. Then open the project folder.
3. Open a PowerShell terminal in the project folder.
4. (Optional) Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

5. Install the required libraries:

   ```powershell
   python -m pip install -r requirements.txt
   ```

6. Check that the libraries are installed correctly:

   ```powershell
   python -c "import PIL, pygame; print(PIL.__version__, pygame.version.ver)"
   ```

7. Install the **Unifont** font so that Chinese text can display correctly:

   - Open `Materials\fonts\unifont-18.0.01.otf`.
   - Click Install in the font preview window.

## How to Obtain Required Data and Assets

No API keys, credentials, model weights, or network downloads are needed. All required data and assets are included in the project repository. The story data is in `dialogues.csv` and `choices.csv`, and all the images, audio, and fonts are already in the project folder.

## How to Launch the Project and Interact with It

1. Open a PowerShell terminal in the project folder (the folder containing `main.py`).
2. Run the following command:

   ```powershell
   python main.py
   ```

Interaction (mouse only):

- Left click — advance the dialogue, select a choice, inspect an object during exploration, click during a chase, and press buttons.
- Buttons — Save / Load / Help / Menu.
- Exploration — click each object in the scene. The game automatically returns when all objects have been inspected.
- Chase — click 12 times within 4 seconds to survive.
- Save / Load — there are five save slots. Saving stores the current scene index in `saves\saveN.json`. The `saves` folder is created automatically if it does not exist. Loading returns to the saved scene.

Project folder structure:

```
ELSEWHEREfinal/
├── main.py          # entry point: game loop, pages, save/load, chase, exploration
├── function.py      # drawing and audio
├── data.py          # reads the CSV files; endings, exploration, and sound data
├── dialogues.csv    # story script (one row per scene)
├── choices.csv      # choice options
├── requirements.txt
└── Materials/
    ├── images/      # backgrounds, characters, dialogue, menu
    ├── audio/       # 9 mp3 files
    └── fonts/       # unifont-18.0.01.otf (install this)
```

## Expected Outputs (How to Verify Success)

- A window titled ELSEWHERE opens at 1100×650 and displays the main menu.
- Clicking New Game starts the first scene, showing a background, character art, a dialogue box, and text in both Chinese and English.
- Background music plays in the menu and during gameplay (only if pygame-ce is installed).
- Dialogue advances when you click. Choices appear at branch points. Exploration returns automatically when completed. The chase meter fills as you click, and an ending screen appears at the end.
- Saving to a slot creates a file named `saves\saveN.json`. Loading returns to the saved scene.

## Troubleshooting

If something does not work as expected during testing, check the following table:

| Symptom | Fix |
|---|---|
| Chinese text appears as boxes | Install `Materials\fonts\unifont-18.0.01.otf` (see Step 7 above). |
| No audio | Run `python -m pip install pygame-ce==2.5.8`. |
| ModuleNotFoundError: No module named 'PIL' | Run `python -m pip install Pillow==12.3.0`. |
| Missing image, audio, or CSV file errors | Keep the original folder structure. Make sure `dialogues.csv` and `choices.csv` are in the same folder as the .py files. |
