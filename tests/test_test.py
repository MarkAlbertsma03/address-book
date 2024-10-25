import os

import file as fl

def test_success():
    assert 1

def test_fail():
    assert 0

if __name__ == "__main__":
    os.system(f"pytest {os.path.basename(__file__)}")
