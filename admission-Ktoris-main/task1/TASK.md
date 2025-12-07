# Task 1: Autonomous Electric Taxi

## Background
You're programming an autonomous electric taxi. The car has a 100% battery charge and consumes energy based on its driving mode. The taxi needs to calculate if it can reach its destination.

## Battery Consumption Rules
The taxi has three driving modes:
- **Economy mode** (60 km/h): 1% battery per 3 km
- **Normal mode** (90 km/h): 1% battery per 2 km
- **Fast mode** (120 km/h): 1% battery per 1 km

## Your Task
Write a program that:

1. Asks the user for the distance to destination (in km)
2. Asks the user to select driving mode (1, 2, or 3)
3. Calculates if the car can reach the destination with 100% battery
4. Reports the outcome:
   - If successful: remaining battery percentage
   - If unsuccessful: the car cannot reach the destination

## Input Example
```
Enter distance to destination (km): 150
Driving modes:
1 - Economy (60 km/h)
2 - Normal (90 km/h)
3 - Fast (120 km/h)
Select mode (1-3): 2
```

## Output Example

This is one possible format for your output. You can format it differently as long as it includes all required information.
```
=== Journey Result ===
Successfully arrived!
Distance traveled: 150 km
Remaining battery: 25%
```

or

```
=== Journey Result ===
Cannot reach destination
Not enough battery!
```

## Completion Criteria

Your solution is complete when:
- The program accepts distance input and mode selection (1, 2, or 3)
- Battery consumption is calculated correctly for each driving mode
- The program outputs whether the taxi can reach the destination
- If successful, the program shows the remaining battery percentage