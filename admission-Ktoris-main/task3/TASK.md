# Task 3: Forest Search Robot

## Background
A forest fire has been reported in a national park. A search robot has been urgently deployed to scan the area and locate people and animals before the fire spreads. Time is limited as the robot's battery drains with each move.

## Your Task
Create a program that simulates a search robot moving through a forest grid and scanning for people and animals.

**Note:** This is a more complex problem that involves managing the robot's state, the forest map, and the simulation logic. Consider organizing your code into functions, classes, or separate files to make it easier to work with. Good structure will help you manage the complexity.

## Simulation Requirements

### Environment
- The forest is represented as a 10x10 grid
- Initial setup includes:
  - 3 people at random locations
  - 5 animals at random locations
  - The robot starts at position (0, 0)

You can create the forest data by:
- Hardcoding specific test positions
- Generating random positions for people and animals
- Reading positions from a file

### Robot Capabilities
The search robot can:
- Move to adjacent cells (up, down, left, right)
- Scan cells within a 2-cell radius from its current position
- Detect people and animals in scanned cells
- Track its battery level (starts at 100%, each move costs 5%)
- Report what it finds

### Simulation Rules
- The robot moves step by step through the forest
- At each position, it scans nearby cells for people and animals
- When the robot detects someone, it reports the type (person/animal) and location
- The robot continues until it has scanned the entire area or battery runs out
- You decide the robot's movement strategy (systematic grid search, random, etc.)

## Output Example

This is one possible format for your output. You can format it differently as long as it includes all required information.

```
=== FOREST SEARCH ROBOT ===

Starting search at position (0, 0)
Battery: 100%

Move 1: Position (0, 1)
Scanning area...
Found: Person at (1, 2)
Found: Animal at (2, 1)
Battery: 95%

Move 2: Position (0, 2)
Scanning area...
Found: Person at (1, 3)
Battery: 90%

Move 3: Position (1, 2)
Scanning area...
Found: Animal at (3, 3)
Battery: 85%

...

=== SEARCH COMPLETE ===
Total moves: 15
People found: 3/3
Animals found: 5/5
Final battery: 25%
Status: All targets located
```

## Completion Criteria

Your solution is complete when:
- The program creates a 10x10 forest grid with 3 people and 5 animals at random locations
- The robot starts at position (0, 0) with 100% battery
- The robot can move between adjacent cells on the grid
- Each move depletes the battery by 5%
- The robot scans a 2-cell radius from its current position
- When the robot detects a person or animal, it reports the type and coordinates
- The simulation continues until the search is complete or battery runs out
- The program displays the robot's movements and findings
- The program shows a final summary with statistics