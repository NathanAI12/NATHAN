from fat_lady import fat_lady


def test_correct_password():
    assert fat_lady("Caput Draconis") == "Welcome"


def test_lowercase():
    assert fat_lady("caput draconis") == "Welcome"


def test_uppercase():
    assert fat_lady("CAPUT DRACONIS") == "Welcome"


def test_mixed_case():
    assert fat_lady("cApUt DrAcOnIs") == "Welcome"


def test_leading_trailing_spaces():
    assert fat_lady("  Caput Draconis  ") == "Welcome"


def test_wrong_password():
    assert fat_lady("Alohomora") == "Access Denied"


def test_misspelled():
    assert fat_lady("Caput Draconi") == "Access Denied"


def test_no_space():
    assert fat_lady("caputdraconis") == "Access Denied"


def test_empty_string():
    assert fat_lady("") == "Access Denied"


if __name__ == "__main__":
    test_correct_password()
    test_lowercase()
    test_uppercase()
    test_mixed_case()
    test_leading_trailing_spaces()
    test_wrong_password()
    test_misspelled()
    test_no_space()
    test_empty_string()
    print("All tests passed!")
