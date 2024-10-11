import enum as en

class Attribute(en.Enum):
    first_name = en.auto()
    middle_name = en.auto()
    last_name = en.auto()
    phone_number = en.auto()
    email = en.auto()
    social_media = en.auto()
    creation_date = en.auto()

class Platform(en.Enum):
    Discord = en.auto()
    Facebook = en.auto()
    Instagram = en.auto()
    Reddit = en.auto()
    Snapchat = en.auto()
    Twitch = en.auto()
    X = en.auto()
