from age_line import age_line


def test_exact_age():
    assert age_line(17) == "Step forward."


def test_older():
    assert age_line(25) == "Step forward."


def test_younger():
    assert age_line(15) == "Wait 2 more years."


def test_one_year_short():
    assert age_line(16) == "Wait 1 more years."


def test_very_young():
    assert age_line(11) == "Wait 6 more years."


if __name__ == "__main__":
    test_exact_age()
    test_older()
    test_younger()
    test_one_year_short()
    test_very_young()
    print("All tests passed!")
