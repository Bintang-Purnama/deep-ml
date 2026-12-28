def typical(values):
    # values: a list of numbers
    total = 0 
    for v in values :
        total += v 
    # return one number that stands for the whole list
    return total / len(values)
