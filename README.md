Python Word Ladder Solver & Interactive Game:
A Python implementation of the classic Word Ladder problem, featuring shortest-path algorithms and an interactive terminal-based game with additional gameplay mechanics.

Project Overview:
The Word Ladder problem involves transforming a starting word into a target word by changing one character at a time, with every intermediate word required to be valid. 
This project implements multiple approaches to finding the shortest possible word ladder and incorporates an interactive game that allows users to solve word transformations themselves.

Features:
Hamming Distance: Calculates the number of character differences between two equal-length words.
Shortest Path Search: Implements breadth-first search (BFS) to find the shortest word transformation sequence.
Optimized BFS: Uses sets, queues, and predecessor dictionaries to improve search efficiency and reconstruct shortest paths.
Adjacent Word Generation: Generates valid neighboring words by replacing individual characters.
Interactive Gameplay: Allows users to solve randomly selected word transformation challenges.
Backtracking: Allows players to undo their previous move.
Hint System: Provides hints indicating which character position to change.

Technologies & Concepts:
Python
Breadth-First Search (BFS)
Graph Traversal
Queues and Deques
Sets and Dictionaries
Hamming Distance
Exception Handling
Backtracking

Project Structure:
main.py – Contains the word ladder algorithms, helper functions, and interactive game implementation.

Author:
Ebaad Ghaznavi
