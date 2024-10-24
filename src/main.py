from __future__ import annotations
import os
import tabulate as tl

import date as dt
import enumerables as eb
import file as fl
import media as md

class User(object):
    
    def __init__(self, username: str, email: str, address_book: AddressBook,
                 address: Address = None) -> None:
        
        if not isinstance(username, str):
            raise TypeError("unsupported type for username: "
                            f"'{type(username).__name__}'")
        
        if not isinstance(email, str):
            raise TypeError("unsupported type for email: "
                            f"'{type(email).__name__}'")
        
        if not isinstance(address_book, AddressBook):
            raise TypeError("unsupported type for address_book: "
                            f"'{type(username).__name__}'")
        
        if not isinstance(address, Address | None):
            raise TypeError("unsupported type for address: "
                            f"'{type(username).__name__}'")
        
        self.username = username
        self.email = email
        self.address_book = address_book
        self.address = address
    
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
        
        self.address = address
    
    def export_addresses(self, selection: list[Address], path: str) -> None:
        """Exports a selection of addresses into a file."""
        
        if not isinstance(selection, list):
            raise TypeError("unsupported operand type(s) for export_addresses: "
                            f"'{type(self).__name__}' and '{type(selection).__name__}'")
        
        for address in selection:
            if not isinstance(address, Address):
                raise TypeError(f"'selection' contains element {address} of type: "
                                f"{type(selection).__name__}'")
        
        file = fl.Pickle(path)
        file.set_value(selection)
    
    def import_addresses(self, path: str) -> None:
        """Imports a list of addresses from a file."""
        
        file = fl.Pickle(path)
        selection = file.get_value()
        
        if not isinstance(selection, list):
            raise TypeError("imported data is not a list")
        
        for address in selection:
            if not isinstance(address, Address):
                raise TypeError(f"'selection' contains element {address} of type: "
                                f"{type(address).__name__}'")
            
            self.address_book.add_address(address)

class AddressBook(object):
    
    def __init__(self, addresses: list[Address] = None) -> None:
        
        if not isinstance(addresses, list | None):
            raise TypeError("unsupported type for addresses: "
                            f"'{type(addresses).__name__}'")
        
        if addresses is None:
            addresses = []
        
        for address in addresses:
            if not isinstance(address, Address):
                raise TypeError(f"'addresses' contains element {address} of type: "
                                f"{type(address).__name__}'")
            
        self.addresses = addresses
    
    def display_addresses(self, addresses: list[Address] = None) -> None:
        """Displays a selection of addresses."""
        
        if not isinstance(addresses, list | None):
            raise TypeError("unsupported type for addresses: "
                            f"'{type(addresses).__name__}'")
        
        if addresses is None:
            addresses = []
        
        for address in addresses:
            if not isinstance(address, Address):
                raise TypeError(f"'addresses' contains element {address} of type: "
                                f"{type(address).__name__}'")
        
        display_addresses = addresses if addresses else self.addresses
        [address.display_address() for address in display_addresses]
    
    def add_address(self, address: Address) -> None:
        """Adds an address to the address book."""
        
        if not isinstance(address, Address):
            raise TypeError("unsupported type for address: "
                            f"'{type(address).__name__}'")
        
        self.addresses.append(address)
    
    def edit_address(self, address: Address, attribute: eb.Attribute | eb.Platform,
                     value: str | list[str]) -> None:
        """Edits an address in the address book."""
        
        if not isinstance(address, Address):
            raise TypeError("unsupported type for address: "
                            f"'{type(address).__name__}'")
        
        if not isinstance(attribute, eb.Attribute | eb.Platform):
            raise TypeError("unsupported type for attribute: "
                            f"'{type(attribute).__name__}'")
        
        if not isinstance(value, str | list[str]):
            raise TypeError("unsupported type for value: "
                            f"'{type(value).__name__}'")
        
        if address not in self.addresses:
            raise ValueError("'address' is not in address book")
        
        old_address = address
        
        match attribute:
            case eb.Attribute.first_name:
                address.first_name = value
            case eb.Attribute.middle_name:
                address.middle_names = value
            case eb.Attribute.last_name:
                address.last_name = value
            case eb.Attribute.phone_number:
                address.phone_number = value
            case eb.Attribute.email:
                address.email = value
            case attribute if isinstance(attribute, eb.Platform):
                if attribute in address:
                    for media in address.social_media:
                        if media.platform == attribute:
                            media.username = value
                            break
                else:
                    address.social_media.append(md.SocialMedia(attribute, value))
        
        self.addresses.remove_address(old_address)
        self.addresses.add_address(address)
    
    def search_address(self, attribute: eb.Attribute | eb.Platform,
                       value: str = None) -> list[Address]:
        """Returns a list of addresses that match the given attribute and value."""
        
        if not isinstance(attribute, eb.Attribute | eb.Platform):
            raise TypeError("unsupported type for attribute: "
                            f"'{type(attribute).__name__}'")
        
        if not isinstance(value, str | None):
            raise TypeError("unsupported type for value: "
                            f"'{type(value).__name__}'")
        
        matching_addresses = []
        
        # Loops over all addresses in the address book
        for address in self.addresses:
            # Match given attribute to a specific case
            matches = False
            match attribute:
                case eb.Attribute.first_name:
                    # If value matches the attribute or no value is given, approve address
                    if value == address.first_name or not value:
                        matches = True
                case eb.Attribute.middle_name:
                    if value in address.middle_names or not value:
                        matches = True
                case eb.Attribute.last_name:
                    if value == address.last_name or not value:
                        matches = True
                case eb.Attribute.phone_number:
                    if value == address.phone_number or not value:
                        matches = True
                case eb.Attribute.email:
                    if value == address.email or not value:
                        matches = True
                case attribute if isinstance(attribute, eb.Platform):
                    # Loop over all social media of the address
                    for media in address.social_media:
                        # If attribute does not match, continue loop
                        if media.platform != attribute:
                            continue
                        
                        # If value matches the username or no value is given, approve address
                        if value == media.username or not value:
                            matches = True
                            break
                case _:
                    matches = False
            
            if matches:
                matching_addresses.append(address)
        
        return matching_addresses
        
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
        
        if address not in self.addresses:
            raise ValueError("'address' is not in address book")
        
        self.addresses.remove(address)

class Address(object):
    
    def __init__(self, first_name: str, last_name: str,
                 middle_names: list[str] = None, phone_number: str = None,
                 email: str = None, social_media: list[md.SocialMedia] = None,
                 profile_picture: md.ProfilePicture = None) -> None:
        
        if not isinstance(first_name, str):
            raise TypeError("unsupported type for first_name: "
                            f"'{type(first_name).__name__}'")
    
        if not isinstance(last_name, str):
            raise TypeError("unsupported type for last_name: "
                            f"'{type(last_name).__name__}'")
        
        if not isinstance(middle_names, list | None):
            raise TypeError("unsupported type for middle_names: "
                            f"'{type(middle_names).__name__}'")
        
        if middle_names is None:
            middle_names = []
        
        for name in middle_names:
            if not isinstance(name, str):
                raise TypeError(f"'middle_names' contains element {name} of type: "
                                f"{type(name).__name__}'")
        
        if not isinstance(phone_number, str | None):
            raise TypeError("unsupported type for phone_number: "
                            f"'{type(phone_number).__name__}'")
        
        if not isinstance(email, str | None):
            raise TypeError("unsupported type for email: "
                            f"'{type(email).__name__}'")
        
        if not isinstance(social_media, list | None):
            raise TypeError("unsupported type for social_media: "
                            f"'{type(social_media).__name__}'")
        
        if social_media is None:
            social_media = []
        
        for media in social_media:
            if not isinstance(media, md.SocialMedia):
                raise TypeError(f"'social_media' contains element {media} of type: "
                                f"{type(media).__name__}'")
        
        if not isinstance(profile_picture, md.ProfilePicture | None):
            raise TypeError("unsupported type for profile_picture: "
                            f"'{type(profile_picture).__name__}'")
        
        self.first_name = first_name
        self.last_name = last_name
        self.middle_names = middle_names
        self.phone_number = phone_number
        self.email = email
        self.social_media = social_media
        if profile_picture:
            self.profile_picture = profile_picture
        else:
            initials = []
            initials.append(first_name)
            initials += middle_names
            initials.append(last_name)
            path = os.path.join(os.getcwd(), f"{first_name}_{last_name}.png")
            self.profile_picture = md.ProfilePicture(path, initials)
        self.creation_date = dt.Date()
    
    def __repr__(self) -> str:
        return f"{self.first_name} {self.last_name}"
    
    def __contains__(self, attribute: eb.Attribute | eb.Platform) -> bool:
        """Checks if an address contains a given attribute."""
        
        match attribute:
            case eb.Attribute.first_name:
                return True
            case eb.Attribute.middle_name:
                return bool(self.middle_names)
            case eb.Attribute.last_name:
                return True
            case eb.Attribute.phone_number:
                return bool(self.phone_number)
            case eb.Attribute.email:
                return bool(self.email)
            case attribute if isinstance(attribute, eb.Platform):
                for media in self.social_media:
                    if media.platform == attribute:
                        return True
            case _:
                return False
    
    def display_address(self) -> None:
        """Displays the address."""
        
        table = []
        
        full_name = self.first_name
        if self.middle_names:
            full_name += " " + " ".join(self.middle_names)
        full_name += f" {self.last_name}"
        
        table.append(["Name", full_name])
        
        if self.phone_number:
            table.append(["Phone number", self.phone_number])
        
        if self.email:
            table.append(["E-mail", self.email])
        
        for media in self.social_media:
            table.append([media.platform.name, media.username])
        
        self.profile_picture.display_picture()
        
        print(tl.tabulate(table, tablefmt = "fancy_grid"))

if __name__ == "__main__":
    mark = Address("Mark", "Albertsma", ["Kwark"], "+31 6 0", "ma@gmail.com",
                   [md.SocialMedia(eb.Platform.Discord, "MarkAlbertsma03")])
    joachim = Address("Joachim", "Anemaet", ["Joggy"], "+31 6 1", "ja@gmail.com",
                   [md.SocialMedia(eb.Platform.Instagram, "Boulderaar")])
    jinny = Address("Jinny", "Wu", ["Jeinny"], "+31 6 2", "jw@gmail.com",
                   [md.SocialMedia(eb.Platform.Snapchat, "Eitje")])
    
    address_book = AddressBook([mark, joachim, jinny])
    
    print(address_book.search_address(eb.Platform.Discord))
    
    address_book.display_addresses()
