from __future__ import annotations
import os
import pickle as pk
import shutil as sh
import typing as tp
import datetime as dt
import os


class User(object):
    def __init__(self, username:str,email:str,address:Address | None,\
                 address_book:AddressBook | None) -> None:
        self.username = username
        self.email = email
        self.address = address
        self.address_book = address_book
    
    def update_username(self,username:str) -> None:
        """Updates the username of the user."""
        if not isinstance(username, str):
            raise TypeError("unsupported operand type(s) for update_username: "
                            f"'{type(self).__name__}' and '{type(username).__name__}'")
        self.username = username
        
    def update_email(self,email:str) -> None:
        """Updates the email of the user"""
        if not isinstance(email, str):
            raise TypeError("unsupported operand type(s) for update_username: "
                            f"'{type(self).__name__}' and '{type(email).__name__}'")
        self.email = email

    def edit_own_address(self, address:Address) -> None:
        """edit the address of the user"""
        if not isinstance(address, Address):
            raise TypeError("unsupported operand type(s) for update_username: "
                            f"'{type(self).__name__}' and '{type(address).__name__}'")
        self.address = Address
    
    def get_address_book(self) -> AddressBook:
        """get the address book of user"""
        return self.AddressBook
    
    def export_addresses(self,selection: list[Address], path:Pickle) -> Pickle:
        """export a selection of addresses"""
        # if not isinstance(selection, Address):
        #     raise TypeError("unsupported operand type(s) for update_username: "
        #                     f"'{type(self).__name__}' and '{type(selection).__name__}'")
        path.set_value(selection)
    
    def import_addresses(self,path: Pickle) -> None:
        """import a selection of addresses from a file"""
        file = path.get_value()
        for i in file:
            self.address_book.add_address(i)
            
class AddressBook(object):
    def __init__(self,addresses:list[Address]) -> None: 
        self.addresses = addresses
    
    def display_addresses(self,attribute: list[Address] | None) -> None:
        """display a selection of  addresses"""
        if attribute:
            for i in attribute:
                i.display_address()
        else:
            for i in self.addresses:
                i.display_address()
    
    def add_address(self,address: Address) -> None:
        """add address to the addressbook"""
        self.addresses.append(address)
        
    def edit_address(self,Address,attribute:str, value:str) -> None:
        """edit address of the edit book"""
        self.addresses[self.addresses.index(Address)].attribute = value
    
    def search_address(self,attribute:str, value:str | None) -> list[Address]:
        """search addresses by attribute and value (optional)"""
        if value:
            if attribute == 'first_name':
                lijst =  [addresses for addresses in self.addresses if addresses.first_name == value]
            if attribute == 'last_name':
                lijst =  [addresses for addresses in self.addresses if addresses.last_name == value]
            if attribute == 'phone_number':
                lijst =  [addresses for addresses in self.addresses if addresses.phone_number == value]
            if attribute == 'email':
                lijst =  [addresses for addresses in self.addresses if addresses.email == value]
            if attribute == 'social_media':
                lijst =  [addresses for addresses in self.addresses if addresses.social_media == value]
            if attribute == 'creation_date':
                lijst =  [addresses for addresses in self.addresses if addresses.creation_date == value]
            self.display_addresses(lijst)
        if not value:
            if attribute == 'first_name':
                lijst =  [addresses for addresses in self.addresses if addresses.first_name]
            if attribute == 'last_name':
                lijst =  [addresses for addresses in self.addresses if addresses.last_name]
            if attribute == 'phone_number':
                lijst =  [addresses for addresses in self.addresses if addresses.phone_number]
            if attribute == 'email':
                lijst =  [addresses for addresses in self.addresses if addresses.email]
            if attribute == 'social_media':
                lijst =  [addresses for addresses in self.addresses if addresses.social_media]
            if attribute == 'creation_date':
                lijst =  [addresses for addresses in self.addresses if addresses.creation_date]
            self.display_addresses(lijst)
        # newlist = list()
        # for i in lijst:
        #     string = ''
        #     string += i.first_name
        #     if i.middle_names:
        #         string += ' '.join(i.middle_names)+' '
        #     string += i.last_name
        #     newlist.append(string)
        # return newlist, lijst
    
    def remove_address(self,address:Address) -> None: 
        """remove address"""
        self.addresses.remove(address)
    
class Address(object):
    def __init__(self,first_name:str,middle_names:list[str] | None,\
                 last_name:str,phone_number:str,email:str,\
                 social_media:SocialMedia | None,profile_picture:ProfilePicture | None) -> None: 
        self.first_name = first_name
        self.middle_names = middle_names
        self.last_name = last_name
        self.phone_number = phone_number
        self.email = email
        self.social_media = social_media
        self.profile_picture = profile_picture
        self.creation_date = Date()
        
    def display_address(self):
        """display the address"""
        string = '\n'
        string += f'Name: {self.first_name} '
        if self.middle_names:
            string += ' '.join(self.middle_names)+' '
        string += self.last_name
        if self.phone_number:
            string += f"\nPhone number: {self.phone_number}"
        if self.email:
            string += f"\nEmail: {self.email}"
        if self.social_media:
            string += f"\nSocial media: {str(self.social_media)}"
        if self.profile_picture:
            pass # later when we add UI
        string += f"\nCreation date: {str(self.creation_date)}"
        print(string)
        