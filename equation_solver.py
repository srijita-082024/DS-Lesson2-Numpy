import numpy as np

def linear_equation(a, b, x_values):
    """
    Compute y = a*x + b for given x values.
    """
    return a * x_values + b

def quadratic_equation(a, b, c, x_values):
    """
    Compute y = a*x^2 + b*x + c for given x values.
    """
    return a * x_values**2 + b * x_values + c

def main():
    print("Equation Solver using NumPy")
    print("1. Linear Equation (y = ax + b)")
    print("2. Quadratic Equation (y = ax² + bx + c)")
    
    choice = input("Enter your choice (1 or 2): ").strip()
    
    x = np.arange(0, 11)  # x from 0 to 10
    
    if choice == '1':
        print("\nLinear Equation: y = ax + b")
        a = float(input("Enter coefficient a: "))
        b = float(input("Enter coefficient b: "))
        y = linear_equation(a, b, x)
        print(f"\nResults for y = {a}x + {b}:")
        for xi, yi in zip(x, y):
            print(f"x = {xi:2d}, y = {yi:.2f}")
    
    elif choice == '2':
        print("\nQuadratic Equation: y = ax² + bx + c")
        a = float(input("Enter coefficient a: "))
        b = float(input("Enter coefficient b: "))
        c = float(input("Enter coefficient c: "))
        y = quadratic_equation(a, b, c, x)
        print(f"\nResults for y = {a}x² + {b}x + {c}:")
        for xi, yi in zip(x, y):
            print(f"x = {xi:2d}, y = {yi:.2f}")
    
    else:
        print("Invalid choice. Please run the program again.")

if __name__ == "__main__":
    main()
