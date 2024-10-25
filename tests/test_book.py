import os

import unittest

from main import Address, AddressBook, User
import media as md
import enumerables as eb


mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])

address_book = AddressBook([mark, joachim, jinny])

print(address_book.search_address(eb.Platform.Discord))

address_book.display_addresses()

class Test_address_book(unittest.TestCase):
    def test_add_address_valid(self):
        address_book = AddressBook([])
        mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
        address_book.add_adress(mark)
        self.assertIn(mark,address_book.adresses)

    def test_add_address_invalid(self):
        kaas

if __name__ == "__main__":
    os.system(f"pytest {os.path.basename(__file__)}")
