import os
import pickle as pk
import shutil as sh
import typing as tp

cwd = os.getcwd()

class File(object):
    
    def __init__(self, path: str) -> None:
        basepath, extension = os.path.splitext(path)
        
        self.path = path
        self.folder = os.path.dirname(path)
        self.filename = os.path.basename(basepath)
        self.extension = extension
    
    def __repr__(self) -> str:
        """Returns the path of the file."""
        
        return self.path
    
    def __bool__(self) -> bool:
        """Returns true or false based on if the file exists or not."""
        
        return os.path.exists(self.path)
    
    def rename(self, filename: str) -> None:
        """Renames a file."""
        
        new_path = os.path.join(self.folder, filename)
        os.rename(self.path, new_path)
        self.__init__(new_path)
    
    def move(self, path: str) -> None:
        """Moves a file to a new path. The filename must stay the same."""
        
        if self.filename + self.extension != os.path.basename(path):
            raise ValueError("filename does not match")
        
        if not os.path.exists(os.path.dirname(path)):
            os.makedirs(os.path.dirname(path))
        
        sh.move(self.path, path)
        self.__init__(path)
    
    def move_down(self, folders: list[str], create = True) -> None:
        """Moves a file down into the folders listed in order."""
        
        if not isinstance(folders, list):
            raise TypeError("unsupported operand type(s) for move_down: "
                            f"'{type(self).__name__}' and '{type(folders).__name__}'")
        
        new_folder = self.folder
        for folder in folders:
            new_folder = os.path.join(new_folder, folder)
        
        if not os.path.exists(new_folder):
            if not create:
                raise FileNotFoundError("directory created by 'folders' does not exist")
            else:
                os.makedirs(new_folder)
        
        new_path = os.path.join(new_folder, self.filename + self.extension)
        sh.move(self.path, new_path)
        self.__init__(new_path)
    
    def move_up(self, amount: int) -> None:
        """Moves a file up an arbitrary amount of folders."""
        
        if not isinstance(amount, int):
            raise TypeError("unsupported operand type(s) for move_up: "
                            f"'{type(self).__name__}' and '{type(amount).__name__}'")
        
        for x in range(amount):
            self.move(os.path.join(os.path.dirname(self.folder), self.filename + self.extension))
        
    def copy(self, path: str) -> tp.Self:
        """Copies a file to a new path."""
        
        if not os.path.exists(os.path.dirname(path)):
            os.makedirs(os.path.dirname(path))
        
        sh.copyfile(self.path, path)
        return File(path)
    
    def delete(self) -> None:
        """Deletes a file."""
        
        os.remove(self.path)

class Pickle(File):
    
    def __init__(self, path: str) -> None:
        if not path.endswith(".pkl"):
            raise ValueError("not a pkl file")
        
        basepath, extension = os.path.splitext(path)
        
        self.path = path
        self.folder = os.path.dirname(path)
        self.filename = os.path.basename(basepath)
        self.extension = extension
        
        try:
            with open(self.path, "wb") as file:
                pk.dump(None, file)
        except FileExistsError:
            pass
        
    def __repr__(self) -> str:
        """Returns the filename and the value that it contains."""
        
        return f"{self.filename}: {self.get_value()}"
    
    def __str__(self) -> str:
        return repr(self)
    
    def get_value(self):
        """Obtains the current value from the file."""
        
        if not bool(self):
            return
        
        with open(self.path, "rb") as value:
            return pk.load(value)
    
    def set_value(self, value) -> None:
        """Writes any value into the file."""
        
        with open(self.path, "wb") as file:
            pk.dump(value, file)
    
    def pairs(self) -> tuple[str]:
        """Returns the filename and the value that it contains in a tuple."""
        
        return self.filename, self.get_value()
