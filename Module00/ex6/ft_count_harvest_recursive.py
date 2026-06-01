def ft_count_harvest_recursive() -> None:
    limit = int(input("Days until harvest: "))
    def count_help(day: int):
        if(day > limit):
            print("Harvest time!")
            return
        print(f"Day {day}")
        count_help(day + 1)
    count_help(1)
