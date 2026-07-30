# Looping Control

lst = [10, 20, 30, 40, 50]

for x in lst:
    print(x)

st = "welcome"

for x in st:
    print(x)

for x in range(5):      # 0 1 2 3 4
    print(x, end=" ")

print("\n")

for x in range(10, 15):
    print(x, "\t", end=" ")

print("\n")

for x in range(20, 30, 2):      # for(int i=20; i<30; i+=2)
    print(x, "\t", end=" ")

print("\n")

for r in range(4):
    for c in range(4):
        if (r == 0) or (r == 3) or (c == 0) or (c == 3):
            print("*", end="")
        else:
            print(" ", end="")
    print()