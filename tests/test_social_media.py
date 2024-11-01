import os

import enumerables as eb
import media as md

def test_initialisation():
    social_media = md.SocialMedia(eb.Platform.Discord, "Harry")
    
    assert social_media.platform == eb.Platform.Discord
    assert social_media.username == "Harry"

def test_string_discord():
    social_media = md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")
    assert str(social_media) == "@MarkAlbertsma03"

def test_string_facebook():
    social_media = md.SocialMedia(eb.Platform.Facebook, "Darwin")
    assert str(social_media) == "https://www.facebook.com/Darwin"

def test_string_instragram():
    social_media = md.SocialMedia(eb.Platform.Instagram, "Hannah")
    assert str(social_media) == "https://www.instagram.com/Hannah"

def test_string_reddit():
    social_media = md.SocialMedia(eb.Platform.Reddit, "Karel")
    assert str(social_media) == "https://www.reddit.com/user/Karel"

def test_string_snapchat():
    social_media = md.SocialMedia(eb.Platform.Snapchat, "CrazyDude")
    assert str(social_media) == "https://www.snapchat.com/add/CrazyDude"

def test_string_twitch():
    social_media = md.SocialMedia(eb.Platform.Twitch, "Mario")
    assert str(social_media) == "https://www.twitch.tv/Mario"

def test_string_x():
    social_media = md.SocialMedia(eb.Platform.X, "Elon")
    assert str(social_media) == "https://x.com/Elon"

def test_representation():
    social_media = md.SocialMedia(eb.Platform.X, "Peter")
    
    assert repr(social_media) == "X: Peter"

if __name__ == "__main__":
    os.system(f"pytest {os.path.basename(__file__)}")
