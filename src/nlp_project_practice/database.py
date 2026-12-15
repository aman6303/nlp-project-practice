import json
from pathlib import Path


class DatabaseOperations:
    def __init__(self) -> None:

        # getting path of the database
        self.db_path = Path(__file__).resolve().parent.parent.parent / "db.json"


    def add_user(self, name, email, password):
        with open(self.db_path, "r") as rf:
            database = json.load(rf)    # gettinf data as dict

        if email in database:
            return False
        else:
            database[email] = [name, password]
            with open(self.db_path, "w") as wf:
                json.dump(database, wf, indent=4)
            return True


    def check_user(self, email, password):
        with open(self.db_path, "r") as rf:
            database = json.load(rf)
        return password == database[email][1] 
