from nlp_project_practice.auth_service import Auth
from nlp_project_practice.nlp_services import NLPOperations


class CLI:
    def __init__(self):
        self.auth = Auth()
        self.nlp_operations = NLPOperations()
        self.__home_menu()

    def __home_menu(self):
        first_input = input("""
        Hi! How would you like to proceed?
        1. Not a member? Register
        2. Already a member? Login
        3. Exit
        """)

        if first_input == '1':
            self.__registor()
        elif first_input == '2':
            self.__login()
        else:
            self.__exit()

    def __exit(self):
        print("Goodbye!")

    def __registor(self):
        # getting registraction data from cli

        name = input("Enter name: ")
        email = input("Enter email: ")
        password = input("Enter password: ")

        result = self.auth.do_registration(name,email,password)
        if result:
            print("Sucessfully Register, now login")

        else:
            print("user already present, plaese login with your credentials")
        self.__login()

    def __login(self):
        email = input("Enter email: ")
        password = input("Enter password: ")

        result = self.auth.do_login(email,password)
        if result:
            print("Sucessfully login")
            self.__user_menu()
        
        else:
            print("mail or passsword is incorrect")
            self.__login()

    def __user_menu(self):
        second_input = input("""
        Hi! How would you like to proceed?
        1. NER (Named Entity Recognition)
        2. Language Detection
        3. Sentiment Analysis
        4. Logout
        """)

        if second_input == '1':
            self.__ner()
        elif second_input == '2':
            self.__language_detection()
        elif second_input == '3':
            self.__sentiment_analysis()
        else:
            print("Logged out successfully.")
            self.__home_menu()

    def __sentiment_analysis(self):
        para = input("Enter the paragraph: ")

        response = self.nlp_operations.do_sentiment_analysis(para)
        print(response)

        # Return to the user menu so the user can keep using the app
        self.__user_menu()

    def __ner(self):
        para = input("Enter the paragraph: ")

        response = self.nlp_operations.do_ner(para)
        print(response)

        # Return to the user menu so the user can keep using the app
        self.__user_menu()

    def __language_detection(self):

        para = input("Enter the paragraph: ")
        
        response = self.nlp_operations.do_language_detection(para)
        print(response)

        # Return to the user menu so the user can keep using the app
        self.__user_menu()

if __name__ == "__main__":
    app = CLI()