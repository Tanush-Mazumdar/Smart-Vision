danger_things = [
    "car",
    "truck",
    "bus",
    "motorcycle",
    "bicycle",
    "dog",
    "cat"
]

def create_message(name, distance, direction):
    if name in danger_things:
        return (
            f"Warning. "
            f"{name} is "
            f"{distance} "
            f"on {direction}"
        )
    return (
        f"{name} is "
        f"{distance} "
        f"on {direction}"
    )
