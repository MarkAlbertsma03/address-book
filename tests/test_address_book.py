import os

import unittest

from main import Address, AddressBook, User
import media as md
import enumerables as eb


# mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
#                 [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
# joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
#                 [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
# jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
#                 [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])

# address_book = AddressBook([mark, joachim, jinny])

def test_add_address_valid():
    address_book = AddressBook([])
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
            [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    address_book.add_address(mark)
    assert [mark] == address_book.addresses

def test_add_address_valid():
    try:
        address_book = AddressBook([])
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        address_book.add_address(8)
    except TypeError:
        assert True

def test_search_address_valid():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
            [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                 [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark,jinny])
    kaas = address_book.search_address(eb.Attribute.email, "ma@gmail.com")
    assert kaas == [mark]
    kaas = address_book.search_address(eb.Attribute.phone_number, "+31 6 2")
    assert kaas == [jinny]
    kaas = address_book.search_address(eb.Attribute.first_name, "Jinny")
    assert kaas == [jinny]
    kaas = address_book.search_address(eb.Attribute.last_name, "Albertsma")
    assert kaas == [mark]
    kaas = address_book.search_address(eb.Attribute.middle_name, "Kwark")
    assert kaas == [mark]

def test_search_address_valid_attribute():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
            [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                 [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark,jinny])
    invalid = "invalid"
    try:
        kaas = address_book.search_address(invalid, "ma@gmail.com")
    except TypeError:
        assert True

def test_search_address_valid_value():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
            [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                 [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark,jinny])
    invalid = "invalid"
    try:
        kaas = address_book.search_address(eb.Attribute.email, 9)
    except TypeError:
        assert True

def test_search_address_invalid():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", None,
            [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                 [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark,jinny])
    kaas = address_book.search_address(eb.Attribute.email, "ma@gmail.com")
    assert kaas == []

def test_edit_address_valid():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", None,
            [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                 [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark,jinny])
    address_book.edit_address(jinny,eb.Attribute.email,"winny@ju.com")
    assert jinny.email == "winny@ju.com"
    address_book.edit_address(jinny,eb.Attribute.phone_number,"+31 7 0")
    assert jinny.phone_number == "+31 7 0"
    address_book.edit_address(jinny,eb.Attribute.first_name,"jinny")
    assert jinny.first_name == 'jinny'
    address_book.edit_address(jinny,eb.Attribute.middle_name,['jeinny'])
    assert jinny.middle_names == ['jeinny']
    address_book.edit_address(jinny,eb.Attribute.last_name,"wu")
    assert jinny.last_name == 'wu'
    

def test_edit_address_invalid_address():
    try:
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                 [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([jinny])
        address_book.edit_address(8,eb.Attribute.email,"winny@ju.com")
    except TypeError:
        assert True        

def test_edit_address_invalid_attribute():
    try:
        email = 'email'
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                 [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([jinny])
        address_book.edit_address(jinny,email,"winny@ju.com")
    except TypeError:
        assert True

def test_edit_address_invalid_value():
    try:
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                 [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([jinny])
        address_book.edit_address(jinny,eb.Attribute.email,6)
    except TypeError:
        assert True

def test_edit_address_unknown_address():
    try:
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                 [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([])
        address_book.edit_address(jinny,eb.Attribute.email,"winny@ju.com")
    except ValueError:
        assert True

def test_remove_address():
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([jinny])
    address_book.remove_address(jinny)
    assert address_book.addresses == []
    try:
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
            [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        assert address_book.remove_address(mark)
    except ValueError:
        assert True

def test_display_addresses():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
            [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                 [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark,jinny])
    address_book.display_addresses()


if __name__ == "__main__":
    os.system(f"pytest {os.path.basename(__file__)}")
