🐍 Snake Game – Object-Oriented Design Patterns (Python)

A classic Snake Game implemented in Python with a strong emphasis on Object-Oriented Programming and software design patterns.
This project demonstrates how multiple GoF design patterns can work together in a real, non-trivial game system.

🎯 Goal: Learn and demonstrate clean architecture, separation of concerns, and maintainable game design — not just make the game work.

📌 Key Features

Fully object-oriented architecture

Clear separation between game logic, input handling, and state management

Multiple design patterns used together in a cohesive system

Easily extendable (new food, new movement, new game states)

🧠 Design Patterns Used

This project intentionally applies 7 major design patterns:

1️⃣ Singleton — Game

Ensures only one game instance exists

Central controller for game loop and state transitions

2️⃣ State — GameState

Handles different game phases:

MainMenuState

PlayingState

PausedState

GameOverState

Eliminates complex conditional logic (if-else chains)

3️⃣ Command — Input Handling

Encapsulates user input as command objects

Examples:

MoveUpCommand

MoveDownCommand

PauseCommand

Allows flexible key remapping and clean input logic

4️⃣ Composite — Snake Structure

Snake is composed of multiple SnakeSegment objects

Treats the whole snake and its parts uniformly

Enables clean movement and growth logic

5️⃣ Factory Method — Food Creation

Centralized food creation using FoodFactory

Supports:

NormalFood

BonusFood

Makes adding new food types trivial

6️⃣ Strategy — Movement Behavior

Movement logic is interchangeable at runtime

Strategies include:

NormalMovement

ReverseMovement

Enables power-ups and special effects without modifying Snake logic

7️⃣ Observer — Score System

ScoreObserver listens for game events

Automatically updates score when snake eats food

Decouples score tracking from core gameplay

🧩 UML Design

The system is designed before coding, using a clean UML class diagram.

📌 Highlights of the UML design:

Clear inheritance hierarchies

No cyclic dependencies

Proper use of composition, aggregation, and dependency relationships

Exam- and viva-ready design

📷 UML Diagram is available in the repository under /docs/uml/

🛠️ Technologies Used

Language: Python 3

Game Library: Pygame

Design Approach: Object-Oriented Programming (OOP)

Architecture Style: Modular, pattern-driven
