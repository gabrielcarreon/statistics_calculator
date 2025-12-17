def calc(inputs: list[float], mean: float)-> float: 
    output = []
    for input in inputs:
        output.append(round(input - mean, 2))

    return output
