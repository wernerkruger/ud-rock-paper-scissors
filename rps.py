#!/usr/bin/env python3

"""This program plays a game of Rock, Paper, Scissors between two Players,
and reports both Player's scores each round."""

import random
import os
import time

moves = ['rock', 'paper', 'scissors']
move_map = {'r': 'rock', 'p': 'paper', 's': 'scissors'}

"""The Player class is the parent class for all of the Players
in this game"""


class Player:
    def move(self):
        return 'rock'

    def learn(self, my_move, their_move):
        pass


class RockPlayer(Player):
    """A player that always plays 'rock'."""
    def move(self):
        return 'rock'


class RandomPlayer(Player):
    def move(self):
        return random.choice(moves)


class HumanPlayer(Player):
    def move(self):
        while True:
            move = input("Rock, paper, or scissors? ").lower().strip()
            # Check if it's a full word
            if move in moves:
                return move
            # Check if it's a single letter
            elif move in move_map:
                return move_map[move]
            else:
                msg = ("Invalid move. Please enter 'rock', 'paper', "
                       "'scissors', or just 'r', 'p', 's'.")
                print(msg)


class ReflectPlayer(Player):
    def __init__(self):
        self.their_last_move = None

    def move(self):
        if self.their_last_move is None:
            return random.choice(moves)
        return self.their_last_move

    def learn(self, my_move, their_move):
        self.their_last_move = their_move


class CyclePlayer(Player):
    def __init__(self):
        self.my_last_move = None

    def move(self):
        if self.my_last_move is None:
            return random.choice(moves)
        current_index = moves.index(self.my_last_move)
        next_index = (current_index + 1) % len(moves)
        return moves[next_index]

    def learn(self, my_move, their_move):
        self.my_last_move = my_move


def beats(one, two):
    return ((one == 'rock' and two == 'scissors') or
            (one == 'scissors' and two == 'paper') or
            (one == 'paper' and two == 'rock'))


def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


class Game:
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2
        self.p1_score = 0
        self.p2_score = 0

    def reset_game(self):
        """Reset scores and player states."""
        self.p1_score = 0
        self.p2_score = 0
        # Reset player states
        if hasattr(self.p1, 'their_last_move'):
            self.p1.their_last_move = None
        if hasattr(self.p1, 'my_last_move'):
            self.p1.my_last_move = None
        if hasattr(self.p2, 'their_last_move'):
            self.p2.their_last_move = None
        if hasattr(self.p2, 'my_last_move'):
            self.p2.my_last_move = None

    def print_score(self):
        """Print current score with game objective."""
        score_msg = (f"Score - Player 1: {self.p1_score}, "
                     f"Player 2: {self.p2_score} | "
                     f"First to 3 points wins")
        print(score_msg)

    def play_round(self):
        """Play a single round of the game."""
        # Clear screen and print score
        clear_screen()
        self.print_score()
        print()  # Blank line

        move1 = self.p1.move()
        move2 = self.p2.move()
        print(f"\nPlayer 1: {move1}  Player 2: {move2}")

        if beats(move1, move2):
            print("Player 1 wins this round!")
            self.p1_score += 1
        elif beats(move2, move1):
            print("Player 2 wins this round!")
            self.p2_score += 1
        else:
            print("It's a tie!")

        self.p1.learn(move1, move2)
        self.p2.learn(move2, move1)

        # Wait 5 seconds, then clear screen for next round
        time.sleep(5)
        clear_screen()

    def play_game(self):
        """Play the game until someone reaches 3 points."""
        clear_screen()
        print("Game start!")
        clear_screen()

        round_num = 1
        while self.p1_score < 3 and self.p2_score < 3:
            self.play_round()
            round_num += 1

        # Game over - show final results
        clear_screen()
        self.announce_winner()

    def announce_winner(self):
        """Announce the winner and final scores."""
        final_msg = (f"Final Score - Player 1: {self.p1_score}, "
                     f"Player 2: {self.p2_score}\n")
        print(final_msg)
        if self.p1_score >= 3:
            print("Player 1 wins!")
        elif self.p2_score >= 3:
            print("Player 2 wins!")
        else:
            print("It's a tie!")

    def play_again_prompt(self):
        """Ask if player wants to play again."""
        while True:
            prompt = "\nWould you like to play again? (yes/no): "
            response = input(prompt).lower().strip()
            if response in ['yes', 'y']:
                return True
            elif response in ['no', 'n']:
                return False
            else:
                print("Please enter 'yes' or 'no'.")


if __name__ == '__main__':
    p1 = HumanPlayer()
    p2 = RandomPlayer()
    game = Game(p1, p2)

    while True:
        game.play_game()
        if not game.play_again_prompt():
            print("Thanks for playing!")
            break
        game.reset_game()
