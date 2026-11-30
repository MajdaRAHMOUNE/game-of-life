# Conway's Game of Life – Python

## 📌 Project Overview

This project is a Python implementation of **Conway's Game of Life**, a cellular automaton in which cells evolve from one generation to another according to a set of simple rules.

The simulation takes place on a two-dimensional grid where each cell can be either alive or dead. Its next state depends on the number of living neighboring cells.

## 🎯 Features

- Create a grid with customizable width and height.
- Randomly initialize cells according to a specified filling rate.
- Determine whether a cell is alive or dead.
- Count the number of living neighbors around a cell.
- Apply the rules of Conway's Game of Life to calculate the next generation.
- Display each generation in the console.
- Inspect a cell's state and count its living neighbors.

## 📏 Rules of the Game

Each cell evolves according to the following rules:

1. **Underpopulation:** A living cell with fewer than 2 living neighbors dies.
2. **Survival:** A living cell with 2 or 3 living neighbors survives.
3. **Overpopulation:** A living cell with more than 3 living neighbors dies.
4. **Reproduction:** A dead cell with exactly 3 living neighbors becomes alive.

## 🛠️ Technologies and Concepts

- **Language:** Python
- **Module:** `random`
- **Concepts used:**
  - Nested lists (2D grids)
  - Boolean values (`True` and `False`)
  - Loops and conditional statements
  - Functions
  - Random initialization
  - Grid-based simulation

## ⚙️ How It Works

The simulation follows these steps:

1. Create an empty grid.
2. Randomly initialize the cells based on the filling rate.
3. Display the initial grid.
4. Ask the user to enter the coordinates of a cell.
5. Display its state and the number of living neighbors.
6. Calculate the next generation using the Game of Life rules.
7. Display each new generation.

A temporary grid is used to calculate the next generation without modifying the current generation prematurely.


## 🧪 Tests and Validation

The program was tested using different configurations to verify its behavior.

| Test | Description | Expected Result |
|---|---|---|
| Empty Grid | A grid with 0% filling rate | All cells remain dead |
| Full Grid | A 3×3 grid with 100% filling rate | Only the four corner cells remain alive |
| Blinker | An oscillating pattern | Alternates between horizontal and vertical positions |
| Block | A stable pattern | Remains unchanged across generations |
| Grid Boundaries | Cells located at the edges and corners | Neighbors are counted correctly without index errors |

### Example: Blinker Pattern

Initial configuration:

```text
.....
.....
.###.
.....
.....
```

After one generation:

```text
.....
..#..
..#..
..#..
.....
```

After two generations:

```text
.....
.....
.###.
.....
.....
```

## 📚 What I Learned

Through this project, I practiced:

- Working with two-dimensional lists in Python.
- Using Boolean values to represent cell states.
- Managing grid boundaries and neighboring cells.
- Applying conditional rules to simulate cell evolution.
- Using temporary grids to calculate successive generations.
- Designing and testing a simulation through different scenarios.

---

**Project:** Python Mini-Project – Game of Life  
**Language:** Python
