def age_line(age: int) -> str:
    """Dumbledore's Age Line around the Goblet of Fire.

    Students must be 17 or older to enter. Younger students are told
    how many years they must wait.
    """
    if age >= 17:
        return "Step forward."
    return f"Wait {17 - age} more years."


if __name__ == "__main__":
    print(age_line(17))   # Step forward.
    print(age_line(25))   # Step forward.
    print(age_line(15))   # Wait 2 more years.
