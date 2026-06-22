# Updated Product Requirement Document: Connect 4 Game in Python/Pygame

## 1. Project Overview

The goal of this project is to create a polished Connect 4 game using Python and Pygame. The game should allow users to play either against another human player or against a computer-controlled opponent. The game should include custom player names, strong visual presentation, smooth gameplay, and an intelligent AI opponent powered by the minimax algorithm.

The final product should feel complete enough to be used as a portfolio or school project. It should demonstrate programming ability through clean game logic, a graphical user interface, artificial intelligence, and organized code structure.

## 2. Project Goals

The main goals of this project are:

* Build a fully playable Connect 4 game.
* Use Pygame to create an interactive visual interface.
* Support two game modes:

  * Player vs. Player
  * Player vs. Computer
* Allow users to enter custom player names.
* Implement a computer opponent using the minimax algorithm.
* Include polished graphics, menus, buttons, animations, and win effects.
* Correctly detect wins, losses, and draws.
* Keep the code organized and expandable.

## 3. Target Users

The game is designed for casual users who want to play Connect 4 on a computer. It is also designed to show programming skill, especially in game development, user interface design, and AI decision-making.

Potential users include:

* Students
* Friends playing locally on one computer
* Teachers reviewing the project
* Portfolio reviewers
* Casual players interested in strategy games

## 4. Core Features

### 4.1 Main Menu

When the game opens, the user should see a polished main menu.

The main menu should include:

* Game title: “Connect 4”
* Button: “Player vs. Player”
* Button: “Player vs. Computer”
* Button: “Settings” or “Options”
* Button: “Quit”

The menu should use clean fonts, readable text, and hover effects on buttons.

### 4.2 Custom Player Names

Before starting a game, users should be able to enter custom names.

In Player vs. Player mode:

* Player 1 enters their name.
* Player 2 enters their name.

In Player vs. Computer mode:

* The human player enters their name.
* The computer name can default to “Computer” or “AI.”

The entered names should appear during gameplay, including:

* Turn indicator
* Winner message
* Scoreboard, if score tracking is added

Example messages:

* “Safy’s Turn”
* “Alex Wins!”
* “Computer Wins!”

### 4.3 Player vs. Player Mode

In this mode, two local players take turns on the same computer.

Requirements:

* Each player has a unique piece color.
* The game clearly shows whose turn it is.
* Players place pieces by clicking a column.
* The game prevents moves in full columns.
* The game checks for wins after every move.
* The game checks for draws when the board is full.
* The winner is displayed using the player’s custom name.

### 4.4 Player vs. Computer Mode

In this mode, the player competes against a minimax AI opponent.

Requirements:

* The human player enters a custom name.
* The computer plays automatically after the human move.
* The computer uses minimax to choose its move.
* The computer only chooses valid columns.
* The game clearly shows when it is the player’s turn and when the computer is thinking.
* The game detects whether the player or computer wins.
* The game detects draws.

The AI should feel strategic rather than random.

## 5. Minimax AI Requirements

The computer opponent should use the minimax algorithm to evaluate possible future moves.

### 5.1 Basic Minimax Behavior

The AI should:

* Simulate possible future moves.
* Score board positions.
* Choose the move with the best score.
* Try to win when possible.
* Block the player from winning.
* Prefer strong board positions, especially the center column.
* Avoid moves that allow the player to win immediately.

### 5.2 Depth Limit

Because Connect 4 has many possible move combinations, the minimax algorithm should use a depth limit.

Recommended depth:

* Easy: depth 2
* Medium: depth 4
* Hard: depth 5 or 6

For the main version of the project, the recommended default is **Medium difficulty with depth 4**.

### 5.3 Alpha-Beta Pruning

To make the AI faster, the minimax algorithm should include alpha-beta pruning.

Alpha-beta pruning helps the AI skip branches of the game tree that do not need to be fully searched. This makes the computer opponent faster while still making strong decisions.

### 5.4 Board Scoring System

The AI should use a scoring function to evaluate the board.

The scoring system should reward:

* Four in a row for the AI
* Three in a row with an open space
* Two in a row with open spaces
* Control of the center column
* Blocking the player’s possible wins

The scoring system should punish:

* Allowing the player to get four in a row
* Allowing the player to create strong three-in-a-row threats
* Choosing columns that lead to an immediate loss

Example scoring idea:

* AI has 4 in a row: very high positive score
* Human has 4 in a row: very high negative score
* AI has 3 in a row and 1 empty space: positive score
* Human has 3 in a row and 1 empty space: negative score
* AI controls center column: small positive score

## 6. Visual and UI Requirements

The game should look more polished than a basic class project.

Recommended visual features:

* Main menu with styled buttons
* Custom player name input screen
* Clean Connect 4 board
* Smooth circular pieces
* Hover preview before placing a piece
* Simple falling-piece animation
* Highlighted winning four pieces
* Game-over overlay
* Restart, menu, and quit buttons
* Clear turn indicator
* Optional scoreboard

Suggested color scheme:

* Background: dark blue, dark gray, or gradient-style background
* Board: bright blue
* Player 1 piece: red
* Player 2 or computer piece: yellow
* Text: white or light-colored
* Buttons: contrasting color with hover effect

The visuals do not need to be professional-level, but they should look intentional, clean, and complete.

## 7. Controls

The game should primarily use mouse controls.

Required controls:

* Move mouse over a column to preview where a piece will drop.
* Left-click a column to place a piece.
* Click menu buttons to choose game mode.
* Click text boxes to enter player names.
* Click restart/menu/quit buttons after the game ends.

Optional keyboard controls:

* `Enter` to confirm typed names
* `Backspace` to delete characters while typing
* `R` to restart
* `M` to return to menu
* `Esc` to quit

## 8. Game Flow

### 8.1 Startup Flow

1. User opens the game.
2. Main menu appears.
3. User chooses Player vs. Player or Player vs. Computer.
4. User enters custom player name or names.
5. Game board loads.

### 8.2 Gameplay Flow

1. Current player’s name is displayed.
2. Player moves mouse over a column.
3. Game shows a hover preview.
4. Player clicks a valid column.
5. Piece drops into the lowest available row.
6. Game checks for a win.
7. Game checks for a draw.
8. If the game continues, the turn changes.
9. In Player vs. Computer mode, the AI calculates and plays its move.
10. The game continues until a player wins or the board fills.

### 8.3 Game Over Flow

1. Game detects a win or draw.
2. Winning four pieces are highlighted.
3. A game-over message appears.
4. User can:

   * Restart the same mode
   * Return to main menu
   * Quit the game

## 9. Functional Requirements

The game must be able to:

* Display a polished main menu.
* Let users select Player vs. Player or Player vs. Computer.
* Let users enter custom player names.
* Draw a standard 7-column by 6-row Connect 4 board.
* Let users place pieces with mouse clicks.
* Prevent pieces from being placed in full columns.
* Alternate turns correctly.
* Display the current player’s name.
* Implement a minimax AI opponent.
* Use alpha-beta pruning for AI optimization.
* Detect horizontal wins.
* Detect vertical wins.
* Detect diagonal wins in both directions.
* Detect draws.
* Display the correct winner name.
* Highlight the winning pieces.
* Allow restarting, returning to menu, and quitting.

## 10. Non-Functional Requirements

The game should:

* Run smoothly on a normal computer.
* Respond quickly to clicks.
* Avoid long AI delays.
* Have clean, readable, organized code.
* Be visually polished enough for a portfolio or school showcase.
* Avoid crashing during normal gameplay.
* Be easy to use without outside instructions.
* Be structured so new features can be added later.

## 11. Recommended File Structure

```text
connect4/
│
├── main.py
├── game.py
├── board.py
├── ai.py
├── ui.py
├── button.py
├── input_box.py
├── constants.py
└── assets/
    ├── fonts/
    ├── sounds/
    └── images/
```

### main.py

Starts the program and runs the main game loop.

### game.py

Manages game states, turns, game modes, player names, win logic, and restart behavior.

### board.py

Stores the Connect 4 board, places pieces, checks valid moves, and checks win conditions.

### ai.py

Contains the minimax algorithm, alpha-beta pruning, and board scoring logic.

### ui.py

Draws the board, text, menus, buttons, overlays, and visual effects.

### button.py

Defines reusable button objects with hover and click behavior.

### input_box.py

Defines reusable text input boxes for custom player names.

### constants.py

Stores screen size, colors, row count, column count, fonts, and other shared values.

## 12. Suggested Game States

The game should use different states to organize the program.

Recommended states:

* `MAIN_MENU`
* `NAME_INPUT`
* `PLAYING`
* `AI_THINKING`
* `GAME_OVER`
* `SETTINGS`

Using game states will make the project cleaner and easier to debug.

## 13. Possible Extra Features

These features are optional but would make the project stronger:

* Difficulty selection:

  * Easy: shallow minimax depth
  * Medium: balanced minimax depth
  * Hard: deeper minimax depth
* Score tracking between rounds
* Sound effects for piece drops and wins
* Background music
* Animated falling pieces
* Theme selection
* Custom piece colors
* Undo button
* Tutorial or rules screen
* AI thinking animation
* Save player names during the session

## 14. Testing Plan

### 14.1 Board Tests

* Place a piece in an empty column.
* Place multiple pieces in the same column.
* Confirm pieces stack from bottom to top.
* Try placing a piece in a full column.
* Confirm invalid moves are rejected.

### 14.2 Win Detection Tests

* Test horizontal wins.
* Test vertical wins.
* Test diagonal upward wins.
* Test diagonal downward wins.
* Confirm the game does not falsely detect a win.

### 14.3 Draw Tests

* Fill the board without a winner.
* Confirm the game displays a draw message.

### 14.4 Player Name Tests

* Enter names for both players.
* Confirm names appear during gameplay.
* Confirm the correct name appears in the winner message.
* Confirm empty names are handled with default names such as “Player 1” and “Player 2.”

### 14.5 AI Tests

* Confirm the AI only chooses valid columns.
* Confirm the AI blocks an immediate player win.
* Confirm the AI takes a winning move when available.
* Confirm the AI prefers strong positions.
* Confirm the AI does not freeze the game for too long.
* Test different minimax depths if difficulty settings are added.

### 14.6 UI Tests

* Test all main menu buttons.
* Test text input boxes.
* Test restart button.
* Test return-to-menu button.
* Test quit button.
* Confirm hover effects work.
* Confirm winning pieces are highlighted.
* Confirm game-over overlay appears correctly.

## 15. Success Criteria

The project will be considered successful if:

* Users can play a complete game of Connect 4.
* Player vs. Player mode works correctly.
* Player vs. Computer mode works with minimax AI.
* The AI makes strategic moves instead of random moves.
* Custom player names work correctly.
* The game detects all win types and draws.
* The interface is visually polished and easy to use.
* The user can restart or return to the menu after a game.
* The code is organized into multiple files.
* The game runs without crashing during normal use.

## 16. Project Timeline

### Phase 1: Core Board Logic

* Create board data structure.
* Add piece placement.
* Add valid move checking.
* Add turn switching.
* Add win and draw detection.

### Phase 2: Basic Pygame Board

* Draw board graphics.
* Draw empty spaces.
* Draw player pieces.
* Add mouse click controls.
* Add current turn display.

### Phase 3: Menus and Player Names

* Create main menu.
* Add game mode selection.
* Create name input screen.
* Display custom names during gameplay.

### Phase 4: Minimax AI

* Add AI move selection.
* Add board scoring function.
* Add minimax algorithm.
* Add alpha-beta pruning.
* Add depth limit.
* Test AI decision-making.

### Phase 5: Visual Polish

* Add hover preview.
* Add falling-piece animation.
* Add highlighted winning pieces.
* Improve buttons.
* Add game-over overlay.
* Add restart/menu/quit options.

### Phase 6: Testing and Final Cleanup

* Test all win conditions.
* Test player names.
* Test AI behavior.
* Fix bugs.
* Organize files.
* Add comments where useful.
* Prepare final version.

## 17. Final Deliverable

The final deliverable should be a polished Python/Pygame Connect 4 game with:

* Main menu
* Player vs. Player mode
* Player vs. Computer mode
* Custom player names
* Minimax AI with alpha-beta pruning
* Graphical board
* Hover preview
* Win detection
* Draw detection
* Highlighted winning pieces
* Game-over screen
* Restart, menu, and quit options
* Organized source code
