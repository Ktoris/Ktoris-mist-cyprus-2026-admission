distance = int(input("Enter distance to destination (km): "))
mode = (input("""Driving modes:
1 - Economy (60 km/h)
2 - Normal (90 km/h)
3 - Fast (120 km/h)
Select mode (1-3):  """))
economy = 3
economy_speed = 60
normal = 2
normal_speed = 90
fast = 1
fast_speed = 120
battery = 100

if mode == "1":
    remaining_battery = battery - (distance / economy)


elif mode == "2":
    remaining_battery = battery - (distance / normal)

else:
    remaining_battery = battery - (distance / fast)
#Could do elif mode == "3" and then an else statement to prevent user putting other numbers or characters (+maybe add a while loop with a flag i.e format_correct = True)

if remaining_battery >= 0:
    print(f"=== Journey Result === \nSuccessfully arrived!  \nDistance traveled: {distance}  \nRemaining battery: {remaining_battery}%")
else:
    print(f"=== Journey Result === \nFailed to arrive!")
