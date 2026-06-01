def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if not isinstance(seed_type, str):
        print("Seed_type not valid")
        return
    if not isinstance(quantity, int):
        print("Quantity not valid")
        return
    if not isinstance(unit, str):
        print("Unit not valid")
        return
    title = seed_type.capitalize()
    if(unit =="packets"):
        print(f"{title} seeds: {quantity} {unit} available")
        return
    if(unit == "grams"):
        print(f"{title} seeds: {quantity} {unit} total")
        return
    if(unit == "area"):
        print(f"{title} seeds: covers {quantity} square meters")
        return
    elif(unit != "packets" or  unit != "grams" or unit != "area"):
        print("Unknown unit type")
        return

