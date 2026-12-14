import json
from tkinter import Tk, Label, Button, Entry, scrolledtext, END

from tkinter import messagebox
from nlp_project_practice.auth_service import Auth
from nlp_project_practice.nlp_services import NLPOperations


class GUIUtilities:

    def clear(self, obj):
        """This method will clear all items which are already on the ascree(gui)"""

        # get all the elements using object
        all_elements = obj.pack_slaves()

        # delete elements one by one
        for i in all_elements:
            i.destroy()

        


class GUI:

    def __init__(self):

        self.auth = Auth()  # for doing authentication etc
        self.nlp_operations = NLPOperations()   #perform nlp operations
        self.utilities = GUIUtilities()

        # Load the main GUI window
        self.root = Tk()
        self.root.title('NLPApp')
        self.root.geometry('350x600')
        self.root.configure(bg='#34495E')

        self.login_gui()

        self.root.mainloop() # for continous appeearace of gui app

    def login_gui(self):

        self.utilities.clear(self.root)    # clear which is already on the screen

        heading = Label(self.root, text='NLPApp', bg='#34495E', fg='white')
        heading.pack(pady=(30, 30))
        heading.configure(font=('verdana', 24, 'bold'))

        label1 = Label(self.root, text='Enter Email')
        label1.pack(pady=(10, 10))

        self.email_input = Entry(self.root, width=50)
        self.email_input.pack(pady=(5, 10), ipady=4)

        label2 = Label(self.root, text='Enter Password')
        label2.pack(pady=(10, 10))

        self.password_input = Entry(self.root, width=50, show='*')
        self.password_input.pack(pady=(5, 10), ipady=4)

        login_btn = Button(self.root, text='Login', width=30, height=2, command=self.perform_login)
        login_btn.pack(pady=(10, 10))

        label3 = Label(self.root, text='Not a member?')
        label3.pack(pady=(20, 10))

        redirect_btn = Button(self.root, text='Register Now', command=self.register_gui)
        redirect_btn.pack(pady=(10, 10))

    def register_gui(self):

        self.utilities.clear(self.root)    # clear which is already on the screen

        heading = Label(self.root, text='NLPApp', bg='#34495E', fg='white')
        heading.pack(pady=(30, 30))
        heading.configure(font=('verdana', 24, 'bold'))

        label0 = Label(self.root, text='Enter Name')
        label0.pack(pady=(10, 10))

        self.name_input = Entry(self.root, width=50)
        self.name_input.pack(pady=(5, 10), ipady=4)

        label1 = Label(self.root, text='Enter Email')
        label1.pack(pady=(10, 10))

        self.email_input = Entry(self.root, width=50)
        self.email_input.pack(pady=(5, 10), ipady=4)

        label2 = Label(self.root, text='Enter Password')
        label2.pack(pady=(10, 10))

        self.password_input = Entry(self.root, width=50, show='*')
        self.password_input.pack(pady=(5, 10), ipady=4)

        register_btn = Button(self.root, text='Register', width=30, height=2, command=self.perform_registration)
        register_btn.pack(pady=(10, 10))

        label3 = Label(self.root, text='Already a member?')
        label3.pack(pady=(20, 10))

        redirect_btn = Button(self.root, text='Login Now', command=self.login_gui)
        redirect_btn.pack(pady=(10, 10))

    def perform_registration(self):

        # Fetch data from the registration GUI
        name = self.name_input.get()
        email = self.email_input.get()
        password = self.password_input.get()

        response = self.auth.do_registration(name, email, password)

        if response:
            messagebox.showinfo('Success', 'Registration successful. You can login now')
            self.login_gui()
        else:
            messagebox.showerror('Error', 'Email already exists')

    def perform_login(self):
        email = self.email_input.get()
        password = self.password_input.get()

        response = self.auth.do_login(email, password)

        if response:
            messagebox.showinfo('Success', 'Login successful')
            self.user_home_gui()
        else:
            messagebox.showerror('Error', 'Incorrect email/password')

    def user_home_gui(self):

        self.utilities.clear(self.root) # clear the screen

        heading = Label(self.root, text='Welcome User', bg='#34495E', fg='white')
        heading.pack(pady=(30, 30))
        heading.configure(font=('verdana', 24, 'bold'))

        sentiment_btn = Button(self.root, text='Sentiment Analysis', width=30, height=4, command=self.sentiment_gui)
        sentiment_btn.pack(pady=(10, 10))

        # Left as assignment in the lecture (bind command once ner_gui is implemented)
        ner_btn = Button(self.root, text='Named Entity Recognition', width=30, height=4, command=self.ner_gui)
        ner_btn.pack(pady=(10, 10))

        # Left as assignment in the lecture (bind command once emotion_gui is implemented)
        emotion_btn = Button(self.root, text='Language Detection', width=30, height=4, command=self.language_gui)
        emotion_btn.pack(pady=(10, 10))

        logout_btn = Button(self.root, text='Logout', command=self.login_gui)
        logout_btn.pack(pady=(10, 10))

    def sentiment_gui(self):
        self.utilities.clear(self.root)     # clear the screen

        heading2 = Label(self.root, text='Sentiment Analysis', bg='#34495E', fg='white')
        heading2.pack(pady=(10, 20))
        heading2.configure(font=('verdana', 20))

        label1 = Label(self.root, text='Enter the text')
        label1.pack(pady=(10, 10))

        self.sentiment_input = Entry(self.root, width=50)
        self.sentiment_input.pack(pady=(5, 10), ipady=4)

        sentiment_btn = Button(self.root, text='Analyze Sentiment', command=self.perform_sentiment_analysis)
        sentiment_btn.pack(pady=(10, 10))

        self.sentiment_result = Label(self.root, text='', bg='#34495E', fg='white')
        self.sentiment_result.pack(pady=(10, 10))
        self.sentiment_result.configure(font=('verdana', 16))

        goback_btn = Button(self.root, text='Go Back', command=self.user_home_gui)
        goback_btn.pack(pady=(10, 10))

    def perform_sentiment_analysis(self):
        text = self.sentiment_input.get()
        result = self.nlp_operations.do_sentiment_analysis(text)

        output_to_show = result['label'] + " = " + str(result['score'])
        self.sentiment_result['text'] = output_to_show # adding result to the gui


    def language_gui(self):
        self.utilities.clear(self.root)     # clear the screen

        heading2 = Label(self.root, text='Language Detection', bg='#34495E', fg='white')
        heading2.pack(pady=(10, 20))
        heading2.configure(font=('verdana', 20))

        label1 = Label(self.root, text='Enter the text')
        label1.pack(pady=(10, 10))

        self.sentiment_input = Entry(self.root, width=50)
        self.sentiment_input.pack(pady=(5, 10), ipady=4)

        sentiment_btn = Button(self.root, text='detect language', command=self.perform_language_detection)
        sentiment_btn.pack(pady=(10, 10))

        self.sentiment_result = Label(self.root, text='', bg='#34495E', fg='white')
        self.sentiment_result.pack(pady=(10, 10))
        self.sentiment_result.configure(font=('verdana', 16))

        goback_btn = Button(self.root, text='Go Back', command=self.user_home_gui)
        goback_btn.pack(pady=(10, 10))

    def perform_language_detection(self):
        text = self.sentiment_input.get()
        result = self.nlp_operations.do_language_detection(text)

        output_to_show = result['language'] + " = " + str(result['score']*100)+"% Chances"
        self.sentiment_result['text'] = output_to_show # adding result to the gui

    def ner_gui(self):
        self.utilities.clear(self.root)     # clear the screen

        heading2 = Label(self.root, text='Name Entity Recognition', bg='#34495E', fg='white')
        heading2.pack(pady=(10, 20))
        heading2.configure(font=('verdana', 20))

        label1 = Label(self.root, text='Enter the text')
        label1.pack(pady=(10, 10))

        self.sentiment_input = Entry(self.root, width=50)
        self.sentiment_input.pack(pady=(5, 10), ipady=4)

        sentiment_btn = Button(self.root, text='detect entities', command=self.perform_ner)
        sentiment_btn.pack(pady=(10, 10))

        # Scrollable JSON output box (read-only)
        self.ner_result_box = scrolledtext.ScrolledText(
            self.root,
            width=40,
            height=15,
            bg='#2C3E50',
            fg='#ECF0F1',
            font=('Courier', 8),
            state='disabled'
        )
        self.ner_result_box.pack(pady=(10, 10), padx=15)

        goback_btn = Button(self.root, text='Go Back', command=self.user_home_gui)
        goback_btn.pack(pady=(10, 10))

    def perform_ner(self):
        text = self.sentiment_input.get()
        result = self.nlp_operations.do_ner(text)

        # Format result as pretty-printed JSON
        formatted_json = json.dumps(result, indent=4)

        # Temporarily unlock the box, clear old text, insert JSON, and lock again
        self.ner_result_box.config(state='normal')
        self.ner_result_box.delete('1.0', END)
        self.ner_result_box.insert(END, formatted_json)
        self.ner_result_box.config(state='disabled')

obj = GUI()
