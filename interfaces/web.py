from flask import Flask,render_template, request, redirect, session
from nlp_project_practice.auth_service import Auth
from nlp_project_practice.nlp_services import NLPOperations

app = Flask(__name__)
app.secret_key = "dev-secret-key"

auth_operations = Auth()
nlp_operations = NLPOperations()

@app.route("/")
def login():
    return render_template('login.html')

@app.route("/register")
def register():
    return render_template('register.html')

@app.route("/perform_login", methods=['post'])
def perform_login():
    email = request.form.get('email')
    password = request.form.get('password')

    response = auth_operations.do_login(email, password)
    if response:
        session['logged_in'] = True
        return redirect("/user_profile")
    return render_template("login.html", message="username/password is wrong")

@app.route("/perform_registration", methods=['post'])
def perform_registration():
    name = request.form.get("name")
    email = request.form.get('email')
    password = request.form.get('password')

    response = auth_operations.do_registration(name, email, password)
    if response:
        return render_template('login.html', message= "Registration done! Now You can Login here!")
    return render_template('register.html', message= "User already available! Plaese login!")

@app.route("/user_profile")
def user_profile():
    if session.get("logged_in"):
        return render_template('profile.html')
    else:
        return redirect("/")

@app.route("/perform_ner", methods=["get", "post"])
def perform_ner():
    if session.get("logged_in"):
        if not request.form.get("text"):               # we can also chek using if request.method == "POST"
            return render_template("ner.html")
        text = request.form.get("text")
        result = nlp_operations.do_ner(str(text))

        return render_template('ner.html', result=result)
    else:
        return redirect("/")


@app.route("/perform_sentiment_analysis", methods=["get", "post"])
def perform_sentiment_analysis():
    if session.get("logged_in"):
        if not request.form.get("text"):            # we can also chek using if request.method == "POST"
            return render_template("sentiment.html")
        text = request.form.get("text")
        result = nlp_operations.do_sentiment_analysis(str(text))

        return render_template('sentiment.html', result=result)
    else:
        return redirect("/")

@app.route("/perform_language_detection", methods=["get", "post"])
def perform_language_detection():
    if session.get('logged_in'):
        if not request.form.get("text"):            # we can also chek using if request.method == "POST"
            return render_template("language.html")
        text = request.form.get("text")
        result = nlp_operations.do_language_detection(str(text))

        return render_template('language.html', result=result)
    else:
        return redirect("/")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

app.run(debug=True, port=5001) # it will rerun the code and upadate whenever we fresh the web page (only until we create a new file)--useful for minor cahnges, file stop running whenever u change anything thta will cause error it will stop.