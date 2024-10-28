import os

import media as md

def test_initialisation():
    path = os.path.join(os.getcwd(), "Jason_Storm.png")
    names = ["Jason", "Jack", "Storm"]
    profile_picture = md.ProfilePicture(path, names)
    
    assert os.path.exists(path)
    os.remove(path)

if __name__ == "__main__":
    os.system(f"pytest {os.path.basename(__file__)}")
