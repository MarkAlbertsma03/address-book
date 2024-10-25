import datetime as dm
import os

import date as dt

def test_creation():
    today = dt.Date()
    
    assert today.year == dm.date.today().year, "Year does not match."
    assert today.month == dm.date.today().month, "Month does not match."
    assert today.day == dm.date.today().day, "Day does not match."

def test_faulty_month():
    try:
        test = dt.Date(2024, 13, 12)
        assert False, "The 13th month does not exist."
    except ValueError:
        assert True

def test_faulty_day():
    try:
        test = dt.Date(2024, 2, 30)
        assert False, "February 30th does not exist."
    except ValueError:
        assert True

def test_date_string():
    test = dt.Date(2024, 3, 2)
    assert str(test) == "02-03-2024", "Date is not formatted correctly."

def test_addition():
    test = dt.Date(2024, 1, 1)
    test += 31
    assert test == dt.Date(2024, 2, 1), "Calculated date does not match."

if __name__ == "__main__":
    os.system(f"pytest {os.path.basename(__file__)}")
