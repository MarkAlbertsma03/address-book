import os
import pytest as pt

from main import Address
import media as md
import enumerables as eb

def test_initialisation():
    joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    assert joggy.first_name == "Joachim" 
    assert joggy.middle_names == ["Joggy"]
    assert joggy.last_name == "Anemaet"
    assert joggy.phone_number == "+31 6 1"
    assert joggy.email == "ja@gmail.com"
    assert md.SocialMedia(eb.Platform.Instagram, "Boulderaar") in joggy.social_media

def test_initialisation_without_middle_names():
    joggy = Address("Joachim", "Anemaet", None, "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    assert joggy.middle_names == []

def test_initialisation_without_social_media():
    joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com")
    assert joggy.social_media == []

def test_initialisation_with_profile_picture():
    path = os.path.join(os.getcwd(), "Joachim_Anemaet.png")
    names = ["Joachim", "Joggy", "Anemaet"]
    profile_picture = md.ProfilePicture(path, names)
    joggy = Address("Joachim", "Anemaet", None, "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")],
                    profile_picture)

def test_initialisation_wrong_type_for_first_name():
    with pt.raises(TypeError):
        joggy = Address(56, "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                        [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])

def test_initialisation_wrong_type_for_middle_names():
    with pt.raises(TypeError):
        joggy = Address("Joachim", "Anemaet", {"Joggy"}, "+31 6 1", "ja@gmail.com",
                        [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])

def test_initialisation_wrong_value_for_middle_names():
    with pt.raises(TypeError):
        joggy = Address("Joachim", "Anemaet", [24], "+31 6 1", "ja@gmail.com",
                        [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])

def test_initialisation_wrong_type_for_last_name():
    with pt.raises(TypeError):
        joggy = Address("Joachim", 25, ["Joggy"], "+31 6 1", "ja@gmail.com",
                        [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])

def test_initialisation_wrong_type_for_phone_number():
    with pt.raises(TypeError):
        joggy = Address("Joachim", "Anemaet", ["Joggy"], 12, "ja@gmail.com",
                        [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])

def test_initialisation_wrong_type_for_email():
    with pt.raises(TypeError):
        joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", 32376066,
                        [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])

def test_initialisation_wrong_type_for_social_media():
    with pt.raises(TypeError):
        joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                        {"a": 1, "b": 2})

def test_initialisation_wrong_value_for_social_media():
    with pt.raises(TypeError):
        joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                        [{"a": 1, "b": 2}])

def test_initialisation_wrong_type_for_profile_picture():
    with pt.raises(TypeError):
        joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                        [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")], 123)

def test_representation():
    joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    assert repr(joggy) == "Joachim Anemaet"

def test_contains():
    joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    assert eb.Attribute.first_name in joggy
    assert eb.Attribute.middle_name in joggy
    assert eb.Attribute.last_name in joggy
    assert eb.Attribute.phone_number in joggy
    assert eb.Attribute.email in joggy
    assert eb.Platform.Instagram in joggy
    assert not 2 in joggy

def test_equality():
    joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    other_joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1",
                          "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    assert joggy == other_joggy

def test_equality_wrong_type():
    with pt.raises(TypeError):
        joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                        [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        joggy == 2

def test_display_address():
    joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    joggy.display_address()

if __name__ == "__main__":
    os.system(f"pytest {os.path.basename(__file__)}")
