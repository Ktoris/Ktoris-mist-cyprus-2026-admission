import random


forest = [[f"{x},{y}" for x in range(10)] for y in range(10)]
people = 3
people_locations = []
while len(people_locations) < people:
    x = random.randint(0,9)
    y = random.randint(0, 9)
    if [x, y] not in people_locations:  # Ensure no two people are in the same square
        people_locations.append([x, y])


animals = 5
animal_locations = []
while len(animal_locations) < animals:
    x = random.randint(0, 9)
    y = random.randint(0, 9)
    if [x, y] not in people_locations and [x, y] not in animal_locations:
        animal_locations.append([x, y])


battery = 100
move_cost = 5
radius = 2
people_cords = []
animal_cords = []
move = 0
robot_x = 0
robot_y = 0
visited_cells = []
ideal_cells = []


for x in range(2, 8):
    for y in range(2, 8):
        ideal_cells.append([x, y]) #The strategy: We find cells with distance 2 from the grid so we do not have any scan potential wasted and move along these "ideal cells" by finding the closest one to us and moving one step at a time
def robot():
    global robot_x, robot_y, battery, move, visited_cells, ideal_cells


    def scan():
        print("Scanning...")
        for x in range(max(0, robot_x - radius), min(10, robot_x + radius + 1)):
            for y in range(max(0, robot_y - radius), min(10, robot_y + radius + 1)):
                if [x, y] in people_locations and [x, y] not in people_cords:
                    people_cords.append([x, y])
                    print(f"Found a person at {x, y}")
                if [x, y] in animal_locations and [x, y] not in animal_cords:
                    animal_cords.append([x, y])
                    print(f"Found an animal at {x, y}")






    def distance(cell1, cell2):
        return abs(cell1[0] - cell2[0]) + abs(cell1[1] - cell2[1])




    def get_closest_ideal_cell(robot_coordinates):
        min_distance = 100  # large number so it can be changed
        closest = None
        for cell in ideal_cells:
            if cell not in visited_cells:
                d = distance(robot_coordinates, cell)
                if d < min_distance:
                    min_distance = d
                    closest = cell
        return closest

    target = get_closest_ideal_cell([robot_x, robot_y])

    if target:
        if robot_x < target[0]:
            robot_x += 1
        elif robot_x > target[0]:
            robot_x -= 1
        elif robot_y < target[1]:
            robot_y += 1
        elif robot_y > target[1]:
            robot_y -= 1
    visited_cells.append([robot_x, robot_y])

    move += 1
    battery -= move_cost
    if battery > 0:
        scan() #Can't scan in last move because there is no battery otherwise would have just been scan() without the if statement
    return battery







print("=== FOREST SEARCH ROBOT ===")
print("\n")
print(f"Starting at position {robot_x},{robot_y}")
print(f"Battery {battery}%")
print("\n")

while (len(people_cords) < people or len(animal_cords) < animals) and battery > 0:
    robot()
    print(f"Move {move}: Position ({robot_x} {robot_y}) \nBattery: {battery}%")
    print("\n")



print(f"Search Finished \nTotal moves: {move} \nAnimals found: {len(animal_cords)}/{animals} \nPeople found: {len(people_cords)}/{people} \nBattery: {battery}%")
