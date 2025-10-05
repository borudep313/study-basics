def compound2(initial, factor, no_of_periods):
    final = initial
    for period in range(no_of_periods):
        final *= factor
    return final