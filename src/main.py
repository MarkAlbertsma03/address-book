from __future__ import annotations

import date as dt
import enumerables as eb
import file as fl
import profile as pf

class User(object):
    
    def __init__(self, username: str, email: str, address: Address,
                 address_book: AddressBook) -> None:
        self.username = username
        self.email = email
        self.address = address
        self.address_book = address_book
    
    def update_username(self, username: str) -> None:
        """Updates the username of the user."""
        
        if not isinstance(username, str):
            raise TypeError("unsupported operand type(s) for update_username: "
                            f"'{type(self).__name__}' and '{type(username).__name__}'")
        
        self.username = username
    
    def update_email(self, email: str) -> None:
        """Updates the email of the user."""
        
        if not isinstance(email, str):
            raise TypeError("unsupported operand type(s) for update_email: "
                            f"'{type(self).__name__}' and '{type(email).__name__}'")
        
        self.email = email
    
    def edit_own_address(self, address: Address) -> None:
        """Changes the address of the user."""
        
        if not isinstance(address, Address):
            raise TypeError("unsupported operand type(s) for edit_own_address: "
                            f"'{type(self).__name__}' and '{type(address).__name__}'")
        
        self.address = Address
    
    def get_address_book(self) -> AddressBook:
        """Get the address book of the user."""
        
        return self.address_book
    
    def export_addresses(self, selection: list[Address], path: str) -> None:
        """Export a selection of addresses in a file."""
        if not isinstance(selection, list):
            raise TypeError("unsupported operand type(s) for export_addresses: "
                            f"'{type(self).__name__}' and '{type(selection).__name__}'")
        
        file = fl.Pickle(path)
        file.set_value(selection)
    
    def import_addresses(self, path: str) -> list[Address]:
        """Import a list of addresses from a file."""
        
        file = fl.Pickle(path)
        selection = file.get_value()
        
        for address in selection:
            self.address_book.add_address(address)

class AddressBook(object):
    
    def __init__(self, addresses: list[Address]) -> None:
        self.addresses = addresses
    
    def display_addresses(self, addresses: list[Address]) -> None:
        """Display a selection of addresses."""
        
        if addresses:
            print(address for address in addresses)
        else:
            print(address for address in self.addresses)
    
    def add_address(self, address: Address) -> None:
        """Add an address to the address book."""
        
        self.addresses.append(address)
    
    def edit_address(self, addresss: Address, attribute: eb.Attribute, value: str) -> None:
        """Edit an address in the address book."""
        
        self.addresses[self.addresses.index(Address)].attribute = value
    
    def search_address(self, attribute: eb.Attribute, value: str) -> list[Address]:
        """Search addresses by attribute and value."""
        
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
    
    def remove_address(self, address: Address) -> None: 
        """Removes an address from the address book."""
        
        self.addresses.remove(address)

class Address(object):
    
    def __init__(self, first_name: str, middle_names: list[str], last_name: str,
                 phone_number: str, email: str, social_media: pf.SocialMedia, 
                 profile_picture: pf.ProfilePicture) -> None:
        self.first_name = first_name
        self.middle_names = middle_names
        self.last_name = last_name
        self.phone_number = phone_number
        self.email = email
        self.social_media = social_media
        self.profile_picture = profile_picture
        self.creation_date = dt.Date()
    
    def display_address(self):
        """Displays the address."""
        
        string = "\n"
        string += f"Name: {self.first_name} "
        if self.middle_names:
            string += " ".join(self.middle_names) + " "
        string += self.last_name
        if self.phone_number:
            string += f"\nPhone number: {self.phone_number}"
        if self.email:
            string += f"\nEmail: {self.email}"
        if self.social_media:
            string += f"\nSocial media: {str(self.social_media)}"
        if self.profile_picture:
            self.profile_picture.display_picture()
        string += f"\nCreation date: {str(self.creation_date)}"
        print(string)
