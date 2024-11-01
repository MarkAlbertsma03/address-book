import os
import pytest as pt

from main import Address, AddressBook, User
import enumerables as eb
import file as fl
import media as md

def test_initialisation():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                   [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                      [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    username = "Joggy123"
    email = "joggy@yahoo.com"
    joggy = User(username, email, address_book, joachim)
    
    assert joggy.username == username
    assert joggy.email == email
    assert joggy.address_book == address_book
    assert joggy.address == joachim

def test_initialisation_wrong_type_for_username():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark, joachim, jinny])
        username = 8
        email = "joggy@yahoo.com"
        joggy = User(username, email, address_book, joachim)

def test_initialisation_wrong_type_for_email():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark, joachim, jinny])
        username = "Joggy123"
        email = ["a", "b", "c"]
        joggy = User(username, email, address_book, joachim)

def test_initialisation_wrong_type_for_address_book():
    with pt.raises(TypeError):
        joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        address_book = {1, 2, 3}
        username = "Joggy123"
        email = "joggy@yahoo.com"
        joggy = User(username, email, address_book, joachim)

def test_initialisation_wrong_type_for_address():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark, joachim, jinny])
        username = "Joggy123"
        email = "joggy@yahoo.com"
        joggy = User(username, email, address_book, "abcde")

def test_update_username():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                   [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                      [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    username = "Joggy123"
    email = "joggy@yahoo.com"
    joggy = User(username, email, address_book, joachim)
    
    joggy.update_username("Joggygaming")
    assert joggy.username == "Joggygaming"

def test_update_username_wrong_type():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark, joachim, jinny])
        username = "Joggy123"
        email = "joggy@yahoo.com"
        joggy = User(username, email, address_book, joachim)
        
        joggy.update_username(23.7)

def test_update_email():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                   [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                      [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    username = "Joggy123"
    email = "joggy@yahoo.com"
    joggy = User(username, email, address_book, joachim)
    
    joggy.update_email("joggy@gmail.com")
    assert joggy.email == "joggy@gmail.com"

def test_update_email_wrong_type():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark, joachim, jinny])
        username = "Joggy123"
        email = "joggy@yahoo.com"
        joggy = User(username, email, address_book, joachim)
        
        joggy.update_email([5, 6, 7])

def test_edit_own_address():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                   [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                      [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    username = "Joggy123"
    email = "joggy@yahoo.com"
    joggy = User(username, email, address_book, joachim)
    
    new_joachim = Address("Joachim", "Anemaet", None, "+31 6 1", "jippie@gmail.com",
                    [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    joggy.edit_own_address(new_joachim)
    assert joggy.address == new_joachim

def test_edit_own_address_wrong_type():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark, joachim, jinny])
        username = "Joggy123"
        email = "joggy@yahoo.com"
        joggy = User(username, email, address_book, joachim)
        
        new_joachim = {"a": 1, "b": 2}
        joggy.edit_own_address(new_joachim)

def test_export_addresses():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                   [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                      [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                    [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    address_book = AddressBook([mark, joachim, jinny])
    username = "Joggy123"
    email = "joggy@yahoo.com"
    joggy = User(username, email, address_book, joachim)
    
    selection = [mark, joachim]
    path = os.path.join(os.getcwd(), "test-export-addresses.pkl")
    joggy.export_addresses(selection, path)
    
    pickle = fl.Pickle(path)
    assert os.path.exists(path)
    assert pickle.get_value() == selection
    os.remove(path)

def test_export_addresses_wrong_type_for_selection():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark, joachim, jinny])
        username = "Joggy123"
        email = "joggy@yahoo.com"
        joggy = User(username, email, address_book, joachim)
        
        selection = 3.141592
        path = os.path.join(os.getcwd(), "test-export-addresses-wrong-type-for-selection.pkl")
        joggy.export_addresses(selection, path)

def test_export_addresses_wrong_value_for_selection():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark, joachim, jinny])
        username = "Joggy123"
        email = "joggy@yahoo.com"
        joggy = User(username, email, address_book, joachim)
        
        selection = [mark, "pi", joachim]
        path = os.path.join(os.getcwd(), "test-export-addresses-wrong-value-for-selection.pkl")
        joggy.export_addresses(selection, path)

def test_import_addresses():
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                   [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                      [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    address_book = AddressBook()
    username = "Joggy123"
    email = "joggy@yahoo.com"
    joggy = User(username, email, address_book, joachim)
    
    selection = [mark, joachim]
    path = os.path.join(os.getcwd(), "test-import-addresses.pkl")
    pickle = fl.Pickle(path)
    pickle.set_value(selection)
    
    joggy.import_addresses(path)
    assert joggy.address_book.addresses == selection
    os.remove(path)

def test_import_addresses_wrong_type_for_selection():
    with pt.raises(TypeError):
        joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        address_book = AddressBook()
        username = "Joggy123"
        email = "joggy@yahoo.com"
        joggy = User(username, email, address_book, joachim)
        
        selection = {4, "c", 459.2}
        path = os.path.join(os.getcwd(), "test-import-addresses-wrong-type-for-selection.pkl")
        pickle = fl.Pickle(path)
        pickle.set_value(selection)
        
        joggy.import_addresses(path)
    
    os.remove(path)

def test_import_addresses_wrong_value_for_selection():
    with pt.raises(TypeError):
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                       [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                          [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
        jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                        [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
        address_book = AddressBook([mark, joachim, jinny])
        username = "Joggy123"
        email = "joggy@yahoo.com"
        joggy = User(username, email, address_book, joachim)
        
        selection = [mark, 2.718281828459045]
        path = os.path.join(os.getcwd(), "test-import-addresses-wrong-value-for-selection.pkl")
        pickle = fl.Pickle(path)
        pickle.set_value(selection)
        
        joggy.import_addresses(path)
    
    os.remove(path)

if __name__ == "__main__":
    os.system(f"pytest {os.path.basename(__file__)}")
