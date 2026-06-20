def calculate_cube(n):
    """
    Calculate the cube of a given number.

    Args:
        n (int): The number to calculate the cube of.

    Returns:
        int: The cube of the given number.
    """
    return n ** 3

def main():
    """
    Main function to test the cube calculation.
    """
    num = 5
    cube = calculate_cube(num)
    print(f"The cube of {num} is: {cube}")

if __name__ == "__main__":
    main()