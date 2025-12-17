def calc(items: list[float]) -> float:
    total = 0
    for item in items:
        total+=item
    return round(total/ len(items), 2)
