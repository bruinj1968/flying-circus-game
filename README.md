# Flying Circus Game

A beginner-friendly Python number guessing game with Monty Python-inspired humor.

## About

Flying Circus Game generates a random number from 1 to 10 and challenges the player to guess it within 10 valid attempts. The game gives hints when a guess is too high or too low, handles invalid input without ending the game, and allows the player to quit by entering an exclamation point (!).

This project began as a beginner Python number guessing game. The current version repairs the original game logic for Python 3 while preserving the original concept and Monty Python-inspired personality.

## Requirements

- Python 3
- No additional packages or dependencies are required.

## How to Run

1. Download or clone the repository.
2. Open a terminal in the project folder.
3. Run:

    python flying_circus_game.py

The game will start in the terminal and prompt you to guess a whole number from 1 to 10.

## How to Play

- Guess a whole number from 1 to 10.
- You have 10 valid attempts to guess the correct number.
- The game tells you whether a valid guess is too high or too low.
- Invalid, blank, decimal, and out-of-range entries do not use an attempt.
- Enter an exclamation point (!) at the guessing prompt to quit the game.
- If you guess correctly, the game displays how many attempts you used.
- If you use all 10 attempts without guessing correctly, the game reveals the answer.

## Project Status

The core game has been repaired and is being tested as a small MVP. The current goal is to keep the game close to the original concept while making it playable in Python 3.

Possible future improvements are being kept separate from the MVP so the original project remains simple and beginner-friendly.

## Credits

Original project by GitHub user bruinj1968.

MVP repairs, testing, and documentation by Daqwan Koenig.

This version aims to preserve the original project's concept and Monty Python-inspired personality while repairing the game for modern Python.
