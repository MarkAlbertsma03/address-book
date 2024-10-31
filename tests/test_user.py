import os

import unittest

from main import Address, AddressBook, User
import media as md
import enumerables as eb
import pickle as pk
from file import Pickle



def test_user_init():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    joggy = User('Joggy123','joggy@yahoo.com',address_book,joachim)
    assert joggy.username == "Joggy123"

def test_user_init_false():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    invalid = 8
    try:
        joggy = User(invalid,'joggy@yahoo.com',address_book,joachim)
    except TypeError:
        assert True
    try:
        joggy = User('Joggy123',invalid,address_book,joachim)
    except TypeError:
        assert True
    try:
        joggy = User('Joggy123','joggy@yahoo.com',invalid,joachim)
    except TypeError:
        assert True
    try:
        joggy = User('Joggy123','joggy@yahoo.com',address_book,invalid)
    except TypeError:
        assert True

def test_user_update_username_valid():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    joggy = User('Joggy123','joggy@yahoo.com',address_book,joachim)
    joggy.update_username('Joggygaming')
    assert joggy.username == "Joggygaming"

def test_user_update_username_invalid():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    joggy = User('Joggy123','joggy@yahoo.com',address_book,joachim)
    try:
        joggy.update_username(8)
    except TypeError:
        assert True

def test_user_update_email_valid():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    joggy = User('Joggy123','joggy@yahoo.com',address_book,joachim)
    joggy.update_email('joggy@gmail.com')
    assert joggy.email == "joggy@gmail.com"

def test_user_update_email_invalid():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    joggy = User('Joggy123','joggy@yahoo.com',address_book,joachim)
    try:
        joggy.update_email(8)
    except TypeError:
        assert True

def test_user_edit_own_address_valid():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    joggy = User('Joggy123','joggy@yahoo.com',address_book,joachim)
    joachimnew = Address("Joachim", "Anemaet", None, "+31 6 1", "jippie@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    joggy.edit_own_address(joachimnew)
    assert joggy.address == joachimnew

def test_user_edit_own_address_invalid():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    joggy = User('Joggy123','joggy@yahoo.com',address_book,joachim)
    invalid_address = ['joggy','yay']
    try:
        joggy.edit_own_address(invalid_address)
    except TypeError:
        assert True

def test_export_address():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    joggy = User('Joggy123','joggy@yahoo.com',address_book,joachim)
    path = os.path.join(os.getcwd(), "test_export.pkl")
    pickle = Pickle(path)
    selection = joggy.address_book.search_address(eb.Attribute.first_name, None)
    joggy.export_addresses(selection,path)

def test_import_addresses():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    joggy = User('Joggy123','joggy@yahoo.com',address_book,joachim)
    path = os.path.join(os.getcwd(), "test_import.pkl")
    pickle = Pickle(path)
    selection = joggy.address_book.search_address(eb.Attribute.first_name, None)
    joggy.export_addresses(selection,path)
    address_book = AddressBook([])
    joggy = User('Joggy123','joggy@yahoo.com',address_book,None)
    path = os.path.join(os.getcwd(), "test_import.pkl")
    pickle = Pickle(path)
    joggy.import_addresses(path)