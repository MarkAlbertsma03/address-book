import os

import unittest

from main import Address, AddressBook, User
import media as md
import enumerables as eb


def test_user_init():
    joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    assert joggy.first_name == "Joachim" 

def test_user_init_false():
    invalid = 8
    try:
        joggy = Address(invalid, "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    except TypeError:
        assert True
    try:
        joggy = Address("Joachim", invalid, ["Joggy"], "+31 6 1", "ja@gmail.com",
                [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    except TypeError:
        assert True
    try:
        joggy = Address("Joachim", "Anemaet", invalid, "+31 6 1", "ja@gmail.com",
                [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    except TypeError:
        assert True
    try:
        joggy = Address("Joachim", "Anemaet", ["Joggy"], invalid, "ja@gmail.com",
                [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    except TypeError:
        assert True
    try:
        joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", invalid,
                [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    except TypeError:
        assert True
    try:
        joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                invalid)
    except TypeError:
        assert True
def test_no_media():
    joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                None)
    assert joggy.social_media == []

def test_display_address():
    joggy = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    joggy.display_address()



    
    