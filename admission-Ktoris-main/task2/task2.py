import random
planet_locations = []
total_temp = 0
total_radiation = 0
total_water = 0
total_density = 0
total_locations = 10
lowest_radiation_level = 101 #so it can be changed
lowest_rad_loc = None
highest_temp = -1001
high_temp_loc = None
significant_water = []
for i in range(total_locations):
    planet_locations.append(

    {"id":i+1,
    "temp": random.randint(-80, -20),
    "radiation": random.randint(0, 100),
    "water": random.randint(0, 50),
    "density": random.randint(1, 5),
    }
    )

for location in planet_locations:
    temperature = location["temp"]
    if temperature > highest_temp:
        highest_temp = temperature
        high_temp_loc = location["id"]

    radiation = location["radiation"]
    if radiation < lowest_radiation_level:
        lowest_radiation_level = radiation
        lowest_rad_loc = location["id"]


    water = location["water"]
    if water > 30:
        significant_water.append(location)
    density = location["density"]
    score = 100
    if radiation > 30:
        score -= radiation - 30
    score += water *2
    if temperature > -40:
        score += 5
    if density < 2 or density > 4:
        score -= 10
    location["score"] = score
    total_temp += location["temp"]
    total_radiation += location["radiation"]
    total_water += location["water"]
    total_density += location["density"]

ave_temp = total_temp / total_locations
ave_radiation = total_radiation / total_locations
ave_water = total_water / total_locations
ave_density = total_density / total_locations



most_suitable = max(planet_locations, key=lambda loc: loc["score"])
print("===Planetary Exploration Report=== \n Analyzed locations", total_locations)
print(f"Lowest radiation is #{lowest_rad_loc} with {lowest_radiation_level}. \nHighest temperature is #{high_temp_loc} with {highest_temp} ")
print("Areas with water above 30%:")
for i in range(len(significant_water)):
    location = significant_water[i]
    print(f" Location #{location['id']}: {location['water']}% water ice")
print("\n")

print(f'Best location: #{most_suitable["id"]} \n >Temperature: {most_suitable["temp"]}°C \n >Radiation: {most_suitable["radiation"]} \n >Water ice: {most_suitable["water"]}% \n >Ground Density: {most_suitable["density"]} \n >Suitability Score: {most_suitable["score"]}')
print(f"Area averages: \nTemperature: {ave_temp} \nRadiation: {ave_radiation} units \nWater ice: {ave_water} \nGround Density: {ave_density}")

if most_suitable["score"] > 150:
    print("RECOMMENDATION: Location is suitable for base construction!")
else:
    print("RECOMMENDATION: Location is  not suitable for base construction!")
