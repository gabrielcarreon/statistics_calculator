def calc(inputs: list[float]) -> float:
    sum = 0
    for input in inputs:
        sum +=input * input

    return round(sum / len(inputs))