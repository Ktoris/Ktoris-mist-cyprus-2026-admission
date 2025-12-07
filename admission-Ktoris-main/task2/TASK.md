# Task 2: Planetary Explorer Robot

## Background
A planetary rover has collected soil samples from different locations on a distant planet and sent back the data. Your job is to analyze the measurements and find the best location to build a research base.

## Your Task

Write a program that analyzes the collected data and produces a report about the best location for building a research base.

### Data Requirements
You need to work with 10 locations. Each location has measurements for:
- **Ground temperature**: -80°C to -20°C
- **Radiation level**: 0 to 100 units (lower is better)
- **Water ice presence**: 0% to 50%
- **Ground density**: 1 to 5 (1 = soft sand, 5 = solid rock)

You can create this data by:
- Hardcoding test data
- Generating random values within the specified ranges
- Reading data from a file

You can use any data structure that works for your solution (lists, dictionaries, tuples, etc.).

Example structure:
```python
measurements = [
    {"id": 1, "temp": -45, "radiation": 25, "water": 15, "density": 3},
    {"id": 2, "temp": -60, "radiation": 40, "water": 35, "density": 2},
    # ... 8 more locations
]
```

### Analysis Tasks

Your program should analyze the data to:
1. Find the location with the lowest radiation level
2. Find the location with the highest temperature
3. Identify locations with significant water presence (over 30%)
4. Calculate a suitability score for each location using this formula:
   - Start with base score of 100 points
   - Subtract 1 point for each radiation unit above 30
   - Add 2 points for each percent of water
   - Add 5 points if temperature is above -40°C
   - Subtract 10 points if ground density is less than 2 or greater than 4
5. Determine the best location (highest score)

### Report Generation

Your program should output:
- Total number of analyzed locations
- The best location with all its measurements
- Average values across all locations
- A final recommendation

## Output Example

This is one possible format for your output. You can format it differently as long as it includes all required information.
```
=== PLANETARY EXPLORATION REPORT ===
Analyzed locations: 10

Best location: #7
- Temperature: -35°C
- Radiation: 20 units
- Water ice: 40%
- Ground density: 3
- Suitability score: 95 points

Area averages:
- Temperature: -52°C
- Radiation: 35 units
- Water: 22%

RECOMMENDATION: Location is suitable for base construction!
```

## Completion Criteria

Your solution is complete when:
- The program analyzes 10 locations with all 4 measurements (temperature, radiation, water, density)
- The program calculates a suitability score for each location using the provided formula
- The program determines and displays the best location with its measurements and score
- The program calculates and displays average values across all locations
- The output is clearly formatted and easy to read