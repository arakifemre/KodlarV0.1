print(" X|  1 |  2 |  3 |  4 |  5 |  6 |  7 |  8 |  9 |")
print("-" * 49)
for i in range(1, 10):
    print(f"{i:2d}|", end=" ")
    for j in range(1,10):
        print(f"{i*j:2d} |", end=" ")
    print("\n")
    print("-" * 49)
    