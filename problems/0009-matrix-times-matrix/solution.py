def matrixmul(a: list[list[int | float]],
              b: list[list[int | float]]) -> list[list[int | float]] | int:

    transposed_b = [list(x) for x in zip(*b)]
    final = []

    for m in a:
        c = []

        for n in transposed_b:
            if len(m) != len(n):
                return -1

            c.append(sum(y*z for y, z in zip(m, n)))

        final.append(c)

    return final