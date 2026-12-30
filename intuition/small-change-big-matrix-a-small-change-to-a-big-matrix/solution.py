def compress(change):
    # change: a list of rows, every row the same pattern times some amount
    # return [column, row] with change[i][j] == column[i] * row[j]
    # Edge cases: zero rows; zero columns.
    constants = []
    main_row = None
    change_as_cols = list(zip(*change))
    for i in range(len(change)):
        for j in range(len(change[0])):
            if change[i][j] != 0:
                main_row = change[i]
                for element in change_as_cols[j]:
                    constants.append(element / change[i][j])
                return [constants, main_row]
    return [[0] * len(change), change[0]]
    

