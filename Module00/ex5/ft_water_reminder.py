def ft_water_reminder() -> int:
    daygo = int(input("Days since last watering: "))
    if(daygo > 2):
        print("Water the plants!")
    elif(daygo <= 2):
        print("Plants are fine")
