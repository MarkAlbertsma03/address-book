import matplotlib.pyplot as plt
import script_utilities.functions as ft
import typing as tp

import enumerables as eb
import file as fl

class SocialMedia(object):
    
    def __init__(self, platform: eb.Platform, username: str) -> None:
        self.platform = platform
        self.username = username
    
    def __str__(self) -> str:
        """Returns the URL or format for the platform combined with the username."""
        
        match self.platform:
            case eb.Platform.Discord:
                return f"@{self.username}"
            case eb.Platform.Facebook:
                return f"https://www.facebook.com/{self.username}"
            case eb.Platform.Instagram:
                return f"https://www.instagram.com/{self.username}"
            case eb.Platform.Reddit:
                return f"https://www.reddit.com/user/{self.username}"
            case eb.Platform.Snapchat:
                return f"https://www.snapchat.com/add/{self.username}"
            case eb.Platform.Twitch:
                return f"https://www.twitch.tv/{self.username}"
            case eb.Platform.X:
                return f"https://x.com/{self.username}"
    
    def __repr__(self) -> str:
        """Displays the platform and username."""
        
        return f"{self.platform.name}: {self.username}"
    
    def __eq__(self, other: tp.Self) -> bool:
        """Returns true if the platform and usernames of the social media match."""
        
        return self.platform == other.platform and self.username == other.username

class ProfilePicture(object):
    
    def __init__(self, path: str, names: list[str]) -> None:
        self.image = fl.File(path)
        
        # If the file exists, do not generate a new picture
        if not bool(self.image):
            self.create_standard_picture(names)
    
    def create_standard_picture(self, names: list[str]) -> None:
        """Creates a standard profile picture for a given name."""
        
        ft.download((f"https://ui-avatars.com/api/?name={'+'.join(names)}"
                    "&background=random"),
                    self.image.path)
    
    def display_picture(self) -> None:
        """Displays the profile picture on screen."""
        
        file = plt.imread(self.image.path)
        plt.imshow(file)
