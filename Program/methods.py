def move(step, arr, xsize, ysize, prev_move):
    index = arr.index(0)
    if step == "U" and prev_move != "D":
        if index < xsize:
            return None
        changeIndex = index - xsize
    elif step == "D" and prev_move != "U":
        if index >= xsize * (ysize - 1):
            return None
        changeIndex = index + xsize
    elif step == "L" and prev_move != "R":
        if index % xsize == 0:
            return None
        changeIndex = index - 1
    elif step == "R" and prev_move != "L":
        if index % xsize == xsize - 1:
            return None
        changeIndex = index + 1
    else:
        return None

    newArr = arr.copy()
    newArr[index], newArr[changeIndex] = newArr[changeIndex], newArr[index]
    return newArr
