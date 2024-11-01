import os
import pytest as pt

from main import Address, AddressBook
import enumerables as eb
import media as md

def test_initialisation():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                   [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                      [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    addresses = [mark, joachim, jinny]
    address_book = AddressBook(addresses)
    
    assert address_book.addresses == addresses

def test_initialisation_without_addresses():
    address_book = AddressBook()
    assert address_book.addresses == []

def test_initialisation_wrong_type_for_addresses():
    with pt.raises(TypeError):
        addresses = {"a", "b", "c"}
        address_book = AddressBook(addresses)

def test_initialisation_wrong_value_for_addresses():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        addresses = [mark, joachim, jinny, {"a": 1, "b": 2}]
        address_book = AddressBook(addresses)

def test_display_addresses():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                   [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                      [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark,jinny])
    address_book.display_addresses([joachim])

def test_display_addresses_without_addresses():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                   [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark,jinny])
    address_book.display_addresses()

def test_display_addresses_wrong_type_for_addresses():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark,jinny])
        address_book.display_addresses({2, 3, 4})

def test_display_addresses_wrong_value_for_addresses():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark,jinny])
        address_book.display_addresses([jinny, joachim, "abc"])

def test_add_address():
    address_book = AddressBook([])
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                   [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    
    address_book.add_address(mark)
    assert address_book.addresses == [mark]

def test_add_address_wrong_type():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        address_book = AddressBook([mark])
        
        address_book.add_address(3.141592653589793)

def test_edit_address():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", None,
                   [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark,jinny])
    
    address_book.edit_address(jinny, eb.Attribute.first_name, "Karel")
    assert jinny.first_name == "Karel"
    address_book.edit_address(jinny, eb.Attribute.middle_name, ["Hendrik", "Jan"])
    assert jinny.middle_names == ["Hendrik", "Jan"]
    address_book.edit_address(jinny, eb.Attribute.last_name, "van Kerken")
    assert jinny.last_name == "van Kerken"
    address_book.edit_address(jinny, eb.Attribute.phone_number, "+31 7 0")
    assert jinny.phone_number == "+31 7 0"
    address_book.edit_address(jinny, eb.Attribute.email, "winny@ju.com")
    assert jinny.email == "winny@ju.com"
    address_book.edit_address(jinny, eb.Platform.Snapchat, "EitjeNummer3")
    assert jinny.social_media[0].username == "EitjeNummer3"
    address_book.edit_address(jinny, eb.Platform.Reddit, "WaveMaster")
    assert jinny.social_media[1].username == "WaveMaster"

def test_edit_address_wrong_type_for_address():
    with pt.raises(TypeError):
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([jinny])
        address_book.edit_address(8, eb.Attribute.email, "winny@ju.com")     

def test_edit_address_wrong_type_for_attribute():
    with pt.raises(TypeError):
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([jinny])
        address_book.edit_address(jinny, [1, 2, 3], "winny@ju.com")

def test_edit_address_wrong_type_for_value():
    with pt.raises(TypeError):
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([jinny])
        address_book.edit_address(jinny, eb.Attribute.email, {5, 6, 7})

def test_edit_address_with_unknown_address():
    with pt.raises(ValueError):
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([])
        address_book.edit_address(jinny, eb.Attribute.email, "winny@ju.com")

def test_search_address():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                   [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark,jinny])
    
    result = address_book.search_address(eb.Attribute.first_name, "Jinny")
    assert result == [jinny]
    result = address_book.search_address(eb.Attribute.last_name, "Albertsma")
    assert result == [mark]
    result = address_book.search_address(eb.Attribute.middle_name, "Kwark")
    assert result == [mark]
    result = address_book.search_address(eb.Attribute.phone_number, "+31 6 2")
    assert result == [jinny]
    result = address_book.search_address(eb.Attribute.email, "ma@gmail.com")
    assert result == [mark]
    result = address_book.search_address(eb.Platform.Discord, "MarkAlbertsma03")
    assert result == [mark]

def test_search_address_wrong_type_for_attribute():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark,jinny])
        address_book.search_address(85.37, "ma@gmail.com")

def test_search_address_wrong_type_for_value():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark,jinny])
        address_book.search_address(eb.Attribute.email, {3, 4, 5})

def test_remove_address():
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([jinny])
    
    address_book.remove_address(jinny)
    assert address_book.addresses == []

def test_remove_address_with_unknown_address():
    with pt.raises(ValueError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", None,
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark])
        address_book.remove_address(jinny)

if __name__ == "__main__":
    os.system(f"pytest {os.path.basename(__file__)}")
