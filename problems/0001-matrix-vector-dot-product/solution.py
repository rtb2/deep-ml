def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    
    answer = []
    for l in a:
        if len(l) != len(b):
            return -1
            break
            
        else:
            prod = sum(n*m for n,m in zip(l,b))
            answer.append(prod)
    return answer
