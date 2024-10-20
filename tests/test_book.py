import os

import unittest

from main import Address, AddressBook, User

kaas = Address('joggy', ['van', 'der'],'kook', '+31 06 83022579', 'joggy@gmail.com', 'media', 'pictoer.txt')
worst = Address('worst', ['hoge', 'bomen', 'zullen'],'worstjes', None, 'worstjes@yahoo.com', 'media', 'pictoer.txt')
boek = AddressBook([kaas,worst])
joachim = User('joachim','joggy@hi.com',None,boek)

class Testdisplaybook(unittest.TestCase):
    def test_add_address_valid(self):
        boektest = AddressBook([]) 
        kaas = Address('joggy', ['van', 'der'],'kook', '+31 06 83022579', 'joggy@gmail.com', 'media', 'pictoer.txt')
        worst = Address('worst', ['hoge', 'bomen', 'zullen'],'worstjes', None, 'worstjes@yahoo.com', 'media', 'pictoer.txt')
        boektest.add_address(kaas)
        boektest.add_address(worst)
        print(boektest.addresses, boek.addresses)
        assert boektest.addresses == boek.addresses

    def test_add_address_invalid(self):
        boektest = AddressBook([]) 
        poep = Address('joggy', ['van', 'der'],'kook', '+31 06 83022579', 'joggy@gmail.com', 'media', 'pictoer.txt')
        worst = Address('worst', ['hoge', 'bomen', 'zullen'],'worstjes', None, 'worstjes@yahoo.com', 'media', 'pictoer.txt')
        boektest.add_address(poep)
        boektest.add_address(worst)
        assert boektest.addresses == boek.addresses

if __name__ == "__main__":
    os.system(f"pytest {os.path.basename(__file__)}")
