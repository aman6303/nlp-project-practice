from nlp_project_practice.database import DatabaseOperations


class Auth:

    def __init__(self):
        self.db_operations = DatabaseOperations()

    def do_registration(self, name, email, password):
        return self.db_operations.add_user(name, email, password) # True if user is new

    def do_login(self, email, password):
        return self.db_operations.check_user(email, password)