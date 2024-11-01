import os
import pytest as pt

import file as fl

def test_initialisation():
    path = os.path.join(os.getcwd(), "a.pkl")
    pickle = fl.Pickle(path)
    
    assert os.path.exists(path)
    os.remove(path)

def test_initialisation_wrong_filename():
    with pt.raises(ValueError):
        path = os.path.join(os.getcwd(), "a.txt")
        pickle = fl.Pickle(path)

def test_representation():
    path = os.path.join(os.getcwd(), "a.pkl")
    pickle = fl.Pickle(path)
    
    assert repr(pickle) == "a: None"
    os.remove(path)

def test_string():
    path = os.path.join(os.getcwd(), "a.pkl")
    pickle = fl.Pickle(path)
    
    assert str(pickle) == "a: None"
    os.remove(path)

def test_get_value():
    path = os.path.join(os.getcwd(), "a.pkl")
    pickle = fl.Pickle(path)
    
    assert pickle.get_value() is None
    os.remove(path)

def test_get_value_without_file():
    path = os.path.join(os.getcwd(), "a.pkl")
    pickle = fl.Pickle(path)
    os.remove(path)
    
    assert pickle.get_value() is None

def test_set_value():
    path = os.path.join(os.getcwd(), "a.pkl")
    pickle = fl.Pickle(path)
    value = {1: "abc", 2: [7, 8, 9]}
    
    pickle.set_value(value)
    
    assert pickle.get_value() == value
    os.remove(path)

def test_pairs():
    path = os.path.join(os.getcwd(), "a.pkl")
    pickle = fl.Pickle(path)
    
    assert pickle.pairs() == ("a", None)
    os.remove(path)

if __name__ == "__main__":
    os.system(f"pytest {os.path.basename(__file__)}")
