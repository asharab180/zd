# Mirrored Right-Angled Triangle Pattern

def mirrored_triangle(n):
    for i in range(1, n + 1):
        # print spaces first
        print(" " * (n - i), end="")
        # then print stars
        print("*" * i)

# Example usage
rows = int(input("Enter number of rows: "))
mirrored_triangle(rows)
    