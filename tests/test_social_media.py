import os

import enumerables as eb
import media as md

def test_initialisation():
    social_media = md.SocialMedia(eb.Platform.Discord, "Harry")
    
    assert social_media.platform == eb.Platform.Discord
    assert social_media.username == "Harry"

def test_string():
    social_media = md.SocialMedia(eb.Platform.Instagram, "Hannah")
    
    assert str(social_media) == "https://www.instagram.com/Hannah"

def test_representation():
    social_media = md.SocialMedia(eb.Platform.X, "Peter")
    
    assert repr(social_media) == "X: Peter"

if __name__ == "__main__":
    os.system(f"pytest {os.path.basename(__file__)}")
