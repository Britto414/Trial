def shipping_fee(weight, place):
    if weight <= 0:
        raise ValueError("Weight must be above 0")
    if place == "local":
        return 50.0
    elif place == "national":
        if weight <= 5:
            return 80.0
        elif weight <= 10:
            return 120.0
        else:
            return 180.0
    elif place == "international":
        return 500.0 + weight * 30
    else:
        raise ValueError(f"Unknown destination '{place}'")


def signal_action(colour, is_emergency=False):
    colours = {"red": "Stop", "amber": "Prepare to stop", "green": "Go"}
    action = colours.get(colour.lower(), "Stop and assess")
    return "Yield to emergency vehicle" if is_emergency else action


print(
    shipping_fee(3, "local"),
    shipping_fee(7.5, "national"),
    shipping_fee(2, "international"),
)
print(
    signal_action("RED"), "|", signal_action("blue"), "|", signal_action("green", True)
)
