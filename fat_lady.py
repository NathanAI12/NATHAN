def fat_lady(password: str) -> str:
    """The Fat Lady guards the entrance to the Gryffindor common room.

    She accepts "Caput Draconis" with tolerance for case and
    leading/trailing whitespace, but the spelling must be correct.
    """
    if password.strip().lower() == "caput draconis":
        return "Welcome"
    return "Access Denied"


if __name__ == "__main__":
    # Quick manual tests
    print(fat_lady("Caput Draconis"))        # Welcome
    print(fat_lady("  caput draconis  "))     # Welcome
    print(fat_lady("CAPUT DRACONIS"))         # Welcome
    print(fat_lady("cApUt DrAcOnIs"))         # Welcome
    print(fat_lady("Alohomora"))              # Access Denied
    print(fat_lady("caputdraconis"))          # Access Denied
