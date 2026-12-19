# Maze Solver using A* Algorithm

## Project Overview
A Python-based maze solver that uses the A* Search Algorithm to find the shortest path from a start position to a goal position.

## Features
- Automatic shortest path finding
- A* Search Algorithm
- Manhattan Distance Heuristic
- Wall and obstacle detection
- Maze visualization
- Path and step count display
- No external libraries required

## Technologies Used
- Python
- heapq module
- A* Search Algorithm

## How to Run
1. Clone the repository.
2. Open the project folder.
3. Run:

python main.py

## Symbols
- S = Start
- G = Goal
- # = Wall
- * = Shortest Path
- . = Empty Space

## Algorithm
The A* algorithm uses:
- g(n): Actual cost from start
- h(n): Estimated distance to goal
- f(n): Total estimated cost

Formula:
f(n) = g(n) + h(n)

The project uses Manhattan Distance as its heuristic.

## Author
Shreyash Sahu
