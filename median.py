def calc(items: list[float]) -> float:
    itemsLength = len(items)
    isEven = (itemsLength % 2) == 0
    median1 = items[int(itemsLength / 2)]

    if isEven:
        median2 = items[int((itemsLength / 2) - 1)]
        return round((median1 + median2) / 2, 2)
    else:
        return round(median1, 2)