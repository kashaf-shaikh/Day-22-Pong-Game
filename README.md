# Day 22 – Pong Game

## Overview

This project is a classic two-player Pong Game built using Python's Turtle graphics module and Object-Oriented Programming (OOP).

Two players control their paddles using keyboard keys and try to prevent the ball from passing their side of the screen.

The ball bounces off the top and bottom walls and changes direction when it hits a paddle. When a player misses the ball, the opponent earns a point.

The game also increases the ball's speed after paddle collisions, making the gameplay more challenging.

## Features

- Two-player gameplay.
- Keyboard-controlled paddles.
- Ball movement and bouncing mechanics.
- Collision detection with walls and paddles.
- Automatic score tracking.
- Ball speed increases after paddle collisions.
- Ball resets to the center after a player misses.

## Keyboard Controls

| Player | Key | Action |
|---|---|---|
| Right Player | Up Arrow | Move Up |
| Right Player | Down Arrow | Move Down |
| Left Player | W | Move Up |
| Left Player | S | Move Down |

## Project Structure

```text id="5r8v0a"
Day-22-Pong-Game/
│
├── main.py
├── paddle.py
├── ball.py
└── scoreboard.py
```

## How the Project Works

The project is divided into four Python files. Each file handles a specific responsibility.

### 1. main.py – Main Game Logic

This is the main file that runs the game.

Responsibilities:

- Creates the game screen.
- Initializes both paddles.
- Creates the ball and scoreboard.
- Registers keyboard controls.
- Runs the main game loop.
- Detects collisions with walls and paddles.
- Detects when a player misses the ball.
- Updates the score.

The game loop continuously updates the screen, moves the ball, and checks for collisions.

### 2. paddle.py – Paddle Class

Contains the `Paddle` class, which inherits from Python's Turtle class.

```python
class Paddle(Turtle):
```

Responsibilities:

- Creates rectangular paddles.
- Sets their positions on opposite sides of the screen.
- Moves paddles upward and downward.

Important methods:

| Method | Purpose |
|---|---|
| `move_paddle_up()` | Moves the paddle upward. |
| `move_paddle_down()` | Moves the paddle downward. |

The same class is used to create both players' paddles by passing different X and Y coordinates.

### 3. ball.py – Ball Class

Contains the `Ball` class, which also inherits from the Turtle class.

Responsibilities:

- Creates the ball.
- Controls horizontal and vertical movement.
- Changes direction after collisions.
- Increases ball speed after paddle collisions.
- Resets the ball to the center.

Important methods:

| Method | Purpose |
|---|---|
| `move()` | Moves the ball using X and Y movement values. |
| `bounce_x()` | Reverses horizontal movement. |
| `bounce_y()` | Reverses vertical movement. |
| `reset_position()` | Returns the ball to the center and resets its speed. |

### Ball Movement

The ball's position changes using:

```python
new_x_location = self.xcor() + self.x_move
new_y_location = self.ycor() + self.y_move

self.goto(x=new_x_location, y=new_y_location)
```

The `x_move` and `y_move` attributes control the direction and distance of each movement.

### Ball Speed

```python
self.move_speed *= 0.9
```

After hitting a paddle, the ball's movement delay decreases.

Since the game loop uses `time.sleep(ball.move_speed)`, a smaller delay makes the ball move faster.

### 4. scoreboard.py – ScoreBoard Class

Contains the `ScoreBoard` class, which inherits from the Turtle class.

Responsibilities:

- Tracks the left player's score.
- Tracks the right player's score.
- Displays both scores.
- Updates the scoreboard whenever a player earns a point.

Important methods:

| Method | Purpose |
|---|---|
| `update_scoreboard()` | Refreshes both players' scores. |
| `l_point()` | Increases the left player's score. |
| `r_point()` | Increases the right player's score. |

## Game Mechanics

### 1. Wall Collision

The game checks whether the ball reaches the upper or lower screen boundary.

```python
if ball.ycor() > 280 or ball.ycor() < -280:
    ball.bounce_y()
```

When the condition is true, the ball reverses its vertical direction.

### 2. Paddle Collision

The game checks the distance between the ball and each paddle.

When the ball reaches a paddle, its horizontal direction is reversed using `bounce_x()`.

### 3. Player Misses the Ball

When the ball crosses the right boundary, the left player earns a point.

When the ball crosses the left boundary, the right player earns a point.

After a point is awarded, the ball returns to the center and its speed resets.

## Python Concepts Used

- Object-Oriented Programming (OOP)
- Classes and Objects
- Inheritance
- Constructors (`__init__`)
- `super()` Function
- Instance Attributes and Methods
- Functions
- Conditional Statements
- Boolean Operators (`and`, `or`)
- Turtle Graphics
- Keyboard Event Handling
- Collision Detection
- Game Loops
- Screen Updates and Animation
- Mathematical Operations
- Object Interaction

## Technologies Used

- Python 3
- VS Code
- Python Turtle Module

No external libraries are required.

## How to Run

1. Clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Day-22-Pong-Game
```

3. Run the main file:

```bash
python main.py
```

4. Use the keyboard controls to play with another player.

## What I Learned

Through this project, I learned how to build a two-player game using Object-Oriented Programming and multiple Python modules.

I understood how to control multiple objects, handle keyboard events, detect collisions, and manage ball movement using X and Y coordinates.

I also learned how to increase game difficulty dynamically by changing the ball's movement speed.

---

**Day 22 of 100 Days of Code – Python Bootcamp**