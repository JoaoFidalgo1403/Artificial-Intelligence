# Artificial Intelligence: Bimaru Solver

Project for the **Artificial Intelligence (IA)** course at Instituto Superior Técnico, 2022/2023.

A **Python** program that solves **Bimaru** (Battleship solitaire) puzzles by modelling them as a search problem and solving them with **Recursive Best-First Search (RBFS)**. It solves all 10 of the course's test instances, each in about a second or less.

<p align="center">
  <img src="docs/bimaru-example.png" alt="Bimaru puzzle and its solution" width="760">
</p>
<p align="center"><em>Course instance 01: the given hints (orange) and the solution found by the solver.</em></p>

## Course Objectives

- Introduce the field of Artificial Intelligence and its core ideas
- Give students the basic knowledge of this area of computer science
- Build the foundation for more advanced AI courses

## The Puzzle

A fleet of ships is hidden on a 10×10 grid: one battleship (4 cells), two cruisers (3), three destroyers (2) and four submarines (1). The goal is to find where every ship is, given:

- how many ship cells are in each **row** and **column** (the numbers around the grid)
- a few **hints**: cells known to be water or a specific ship part (top, bottom, left, right, middle or a whole submarine)
- the rule that ships never touch each other, not even diagonally

## How It Works

The puzzle is modelled as a **search problem** on top of the course's search library (`search.py`):

- **State:** a board with the cells placed so far, the remaining row and column counts, and how many ships of each size are left
- **Actions:** place the next ship, largest first, in any position that fits: horizontal or vertical, within the row and column counts, and not touching another ship
- **Goal test:** every row and column count is met and every ship has been placed
- **Heuristic:** the number of ship cells still missing across all rows, used to guide RBFS towards boards that are closer to complete

Before searching, the board is **pre-processed** from the hints: rows and columns with a count of 0 become water, and the cells around each hint are filled in as water where no ship can go. This prunes much of the search space before RBFS starts.

## Running

The program reads an instance from standard input and prints the solved board:

```bash
cd projP42223base
python3 bimaru.py < instances-students/instance01.txt
```

**Input** (row counts, column counts, number of hints, then the hints):

```
ROW	2	3	2	2	3	0	1	3	2	2
COLUMN	6	0	1	0	2	1	3	1	2	4
6
HINT	0	0	T
HINT	1	6	M
HINT	3	2	C
HINT	6	0	W
HINT	8	8	B
HINT	9	5	C
```

**Output** (hints in uppercase, cells found by the solver in lowercase, `.` for water):

```
T.....t...
b.....M..t
......b..m
..C......m
c......c.b
..........
W...t.....
t...b...t.
m.......B.
b....C....
```

Requires Python 3 and NumPy.

## Repository Structure

```
projP42223base/
├── bimaru.py              # The solver: board, state, problem and heuristic
├── search.py              # Search algorithms provided by the course
├── utils.py               # Helpers provided by the course
├── instances-students/    # The course's 10 test instances with expected outputs
└── mytests/               # Our own test cases
```

## Authors

Group 79
- João Fidalgo
- Tomás Cruz
