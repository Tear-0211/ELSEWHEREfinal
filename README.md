# ELSEWHERE

my project ELSEWHERE is a psychological horror visual novel game （interactive narrative）. It was built with Python 3.14, Tkinter, Pillow, and pygame-ce.
The player accidentally entered a strange hotel and must read clues, make choices, explore rooms, and survive a timed chase sequence in order to reach one of several endings.
The main part of the project is a story game with many different choices. It has 694 story scenes and 24 player choices stored in CSV files. It uses a `Game` class and helper functions to show the story in both Chinese and English, handle exploration and chase events, and save the player's progress in JSON files. Different choices can lead to 11 different endings.

## Developer

Chenjia Zhu (Chandra)

## Inputs and Outputs

- Inputs: mouse clicks.
  1. The player clicks to advance dialogue and go to next scene.
  2. click to choose option and jump to accordingly scenes
  3. inspect objects in the scene, and get relevant objects' information during exploration section
  4. click rapidly during the chase sequence (rapidly clicks 12 times in 4 seconds or it will lead to LOST endings)
  5. click on the buttons on MENU pages:
     - NEW GAME: to start playing from the very beginning
     - LOAD GAME: load old saves (5 places), directly jump to saved scenes
     - EXIT: directly close the game
     - SETTINGS: click and jump to the setting page, and show relevant information
  6. click on the buttons on the right during game
     - SAVE: click relevant areas to save your plot and progress
     - LOAD: the same function as the menu one
     - HELP: click and jump to HELP page, where includes HOW TO PLAY instructions
     - MENU: directly return to MENU page

- Outputs:
  story scenes with backgrounds and character art, bilingual dialogue text, sound effects and background music, save files, and ending screens

## Usage example

- run "python main.py"
- click "NEW GAME"
- click through the dialogue
- choose an option when prompted
- click on-screen objects in the scene during exploration
- The game saves your position with index so you can use LOAD to come back
- details buttons function can see INPUT AND OUTPUTS area

## Story Branching Diagram

![Story Branching Diagram](Story_Flowchart.png)

## All Endings

The game has 11 endings, and they use 5 different title screens. The seven "LOST" endings share the same title screen, but each one has different ending text.

| # | Ending | How to reach it | What happens |
|---|---|---|---|
| 1 | LOST / The Hotel Remains | Vote → refuse to vote | The guests refuse, and the player is "Checked In." |
| 2 | LOST / The Hotel Remains | Rest → stay in the lounge | VII keeps saying "Please return to your room", and the player is taken. |
| 3 | LOST / The Hotel Remains | Escape → hide / run back / wait too long | Every door number becomes "7", and the player never returns to the lobby. |
| 4 | LOST / The Hotel Remains | Rule 1 → open the door | The player is dragged away. |
| 5 | LOST / The Hotel Remains | Rule 12 → check the monitor | The player is dragged into the screen. |
| 6 | LOST / The Hotel Remains | Chase 7 → fail (click less than 12 times in 4 seconds) | The player is trapped behind a door marked "7". |
| 7 | LOST / The Hotel Remains | Chase 10 → fail | The corridor disappears, and countless footsteps surround the player. |
| 8 | THE SACRIFICE / The Chosen One | Vote → write my own name | The player becomes part of the seventh guest's shared memory. |
| 9 | THE VACANCY / Someone Was Left Behind | Vote → write Line's name | Line is dragged into his own shadow, and only a blank record sheet is left. |
| 10 | ELSEWHERE / The Memories Remain | Final choice → keep the memories | No one is forced to stay, and the clock moves to 3:18. |
| 11 | THE END / Nothing Remains | Final choice → erase the memories | Everyone forgets, and the hotel door opens at dawn. |

## Technologies

- Python 3.14.6 (tested with the Anaconda distribution)
- Tkinter — the standard Python GUI library used for the window, canvas, and handling clicks
- Pillow — image loading, resizing, and conversion for the Tkinter canvas
- pygame-ce — background music and sound effects (optional; the game still runs without it, just without audio)

## Documentation

- Replication Instructions — how to set up and run the project.
- AI Use and External Resources Disclosure — AI tool usage and third-party asset credits.
