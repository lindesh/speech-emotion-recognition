from flask import Flask, render_template, request, url_for, redirect, flash, send_from_directory, session
# from forms import RegistrationForm, LoginForm
# import pymysql
import mysql.connector
import pandas as pd
import os
from audio_wave import *

APP_ROOT = os.path.dirname(os.path.abspath(__file__))
try:
    # TODO: Update the 'passwd' field with your MySQL root password below.
    mydb = mysql.connector.connect(
        host="localhost", user="root", passwd="@Lindesh2004@", database="emotion_recognition", port=3306)
    cursor = mydb.cursor()
except mysql.connector.Error as e:
    print("Warning: could not connect to MySQL - ", e)
    mydb = None
    cursor = None

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join(APP_ROOT, 'static/image/')
app.config['SECRET_KEY'] = 'b0b4fbefdc48be27a6123605f02b6b86'


def initialize():
    session['loggedin'] = False


@app.route('/')
@app.route('/home')
def home():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/application')
def application():
    return render_template('application.html')


@app.route('/contact', methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        return render_template('contact.html', message ="Message send successfully! We will contact you very soon!")
    return render_template('contact.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        email = request.form['email']
        password1 = request.form['pwd']
        if cursor is None:
            flash("Database unavailable — login disabled", "warning")
            return render_template('login.html', msg="DB unavailable")

        sql = "SELECT * FROM register WHERE email=%s AND pwd=%s"
        cursor.execute(sql, (email, password1))
        results = cursor.fetchall()
        if results and len(results) > 0:
            name = results[0][1]
            session['loggedin'] = True
            session['email'] = email
            flash("Welcome to website", "primary")
            return render_template('application.html', m="Login Success", msg=name)
        else:
            flash("Login failed", "warning")
            return render_template('login.html', msg="Login Failure!!!")
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged Out Successfully!', 'success')
    return redirect(url_for('home'))


@app.route("/register", methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        pwd = request.form['pwd']
        cpwd = request.form['cpwd']

        sql = "select * from register"
        if mydb is None:
            result = pd.DataFrame(columns=['email'])
        else:
            result = pd.read_sql_query(sql, mydb)
        email1 = result['email'].values if 'email' in result.columns else []
        print(email1)
        if email in email1:
            flash("email already existed", "warning")
            return render_template('register.html', msg="email existed")
        if (pwd == cpwd):
            if cursor is None:
                flash("Database unavailable — cannot register", "warning")
                return render_template('register.html', msg="DB unavailable")
            sql = "INSERT INTO register (name,email,pwd,cpwd) VALUES (%s,%s,%s,%s)"
            val = (name, email, pwd, cpwd)
            cursor.execute(sql, val)
            mydb.commit()
            flash("Successfully Registered", "warning")
            return render_template('login.html')
        else:
            flash("Password and Confirm Password not same", '')
        return render_template('register.html')

    return render_template('register.html')


@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        target = os.path.join(APP_ROOT, 'static/audio/')

        if not os.path.isdir(target):
            os.mkdir(target)
        file = request.files["myaudio"]
        filename = file.filename
        if filename == "":
            flash('No File Selected', 'danger')
            return redirect(url_for('application'))

        destination = "/".join([target, filename])
        # Extension check
        ext = os.path.splitext(destination)[1]
        if (ext == ".wav"):
            pass
        else:
            flash("Invalid Extenstions! Please select a .wav audio file only.",
                category="danger")
            return redirect(url_for('application'))

        if not os.path.isfile(destination):
            file.save(destination)

        result = record_audio(record=False, file_loc=destination)
        new_dest = ('static/audio/'+str(filename))


        return render_template("application.html", img_name=filename, emo=result, destination=new_dest)
    return render_template("application.html")

from flask import jsonify

@app.route("/live_predict", methods=["POST"])
def live_predict():
    if "myaudio" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
        
    file = request.files["myaudio"]
    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400
        
    # Create the directory if it doesn't exist
    target = os.path.join(APP_ROOT, 'static/audio/')
    if not os.path.isdir(target):
        os.mkdir(target)
        
    # Save the blob as a file ( browsers usually send .webm or .ogg for MediaRecorder)
    filename = "live_recording.wav"
    destination = os.path.join(target, filename)
    file.save(destination)
    
    try:
        # Pydub/librosa usually handles .webm seamlessly if ffmpeg is around
        # But audio_wave.py's extract_features uses librosa.load which works with webm/ogg.
        emotion = speech_to_emotion(destination)[0].capitalize()
        new_dest = 'static/audio/' + filename
        
        return jsonify({
            "success": True,
            "emotion": emotion,
            "destination": new_dest
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        print("Live predict error:", e)
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
