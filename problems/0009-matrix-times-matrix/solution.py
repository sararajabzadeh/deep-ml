def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    
    if (
        not a
        or not b
        or not a[0]
        or any(len(row) != len(b) for row in a)
        or any(len(row) != len(b[0]) for row in b)
    ):
        return -1

    b_cols = list(zip(*b))
    return [
        [sum(x * y for x, y in zip(row_a, col_b)) for col_b in b_cols]
        for row_a in a
    ]