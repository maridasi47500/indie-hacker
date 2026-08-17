from flask import Flask, render_template, request, session
import os
from yourappdb import query_db, get_db
from flask import g

app = Flask(__name__)
app.secret_key="any string"
def init_db():
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()
init_db()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route("/")
def hello_world():
    user = query_db('select * from contacts')
    the_username = "anonyme"
    one_user = query_db('select * from contacts where first_name = ?',
                [the_username], one=True)
    return render_template("hey.html", users=user, one_user=one_user, the_title="my title")
@app.route("/add_one_user", methods=["GET","POST"])
def add_one_user():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslescountry= query_db("select * from country")

        one_user = query_db("insert into user (username,email,phone,country_id,password,fm) values (:username,:email,:phone,:country_id,:password,:fm)",hey)
        user = query_db('select * from user')

        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        session["current_user_id"]=last_user["id"]
        for x in ['username','email','phone','country_id','password','fm']:
            session[x]=hey[x]


        return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


    touslescountry= query_db("select * from country")

    user = query_db('select * from user')
    one_user = query_db("select * from user limit 1", one=True)
    return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


@app.route("/user_sign_out", methods=["GET","POST"])
def user_sign_out():
    if request.method == 'POST':
        session["current_user_id"]=""
        for x in ['username','email','phone','country_id','password','fm']:
            session[x]=""
        return redirect("/")


@app.route("/user_log_in", methods=["GET","POST"])
def user_login():
    if request.method == 'POST':
        hey=request.form
        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        try:
            session["current_user_id"]=last_user["id"]
            for x in ['username','email','phone','country_id','password','fm']:
                session[x]=hey[x]
        except:
            return render_template("userlogin.html")
    return render_template("userlogin.html")
@app.route("/add_one_country", methods=["GET","POST"])
def add_one_country():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into country (name) values (:name)",hey)
        user = query_db('select * from country')

        return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country")


    user = query_db('select * from country')
    one_user = query_db("select * from country limit 1", one=True)
    return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country")

@app.route("/add_one_programminglanguage", methods=["GET","POST"])
def add_one_programminglanguage():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into programminglanguage (name,short_name) values (:name,:short_name)",hey)
        user = query_db('select * from programminglanguage')

        return render_template("programminglanguageform.html", programminglanguages=user, one_user=one_user, the_title="add new programminglanguage")


    user = query_db('select * from programminglanguage')
    one_user = query_db("select * from programminglanguage limit 1", one=True)
    return render_template("programminglanguageform.html", programminglanguages=user, one_user=one_user, the_title="add new programminglanguage")

@app.route("/add_one_programming_words", methods=["GET","POST"])
def add_one_programming_words():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesprogramminglanguage= query_db("select * from programminglanguage")

        one_user = query_db("insert into programming_words (word,description,programminglanguage_id) values (:word,:description,:programminglanguage_id)",hey)
        user = query_db('select * from programming_words')

        return render_template("programming_wordsform.html", programming_wordss=user, one_user=one_user, the_title="add new programming_words", touslesprogramminglanguage=touslesprogramminglanguage)


    touslesprogramminglanguage= query_db("select * from programminglanguage")

    user = query_db('select * from programming_words')
    one_user = query_db("select * from programming_words limit 1", one=True)
    return render_template("programming_wordsform.html", programming_wordss=user, one_user=one_user, the_title="add new programming_words", touslesprogramminglanguage=touslesprogramminglanguage)

@app.route("/add_one_framework", methods=["GET","POST"])
def add_one_framework():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesprogramminglanguage= query_db("select * from programminglanguage")

        touslesuser= query_db("select * from user")

        one_user = query_db("insert into framework (name,programminglanguage_id,user_id) values (:name,:programminglanguage_id,:user_id)",hey)
        user = query_db('select * from framework')

        return render_template("frameworkform.html", frameworks=user, one_user=one_user, the_title="add new framework", touslesprogramminglanguage=touslesprogramminglanguage, touslesuser=touslesuser)


    touslesprogramminglanguage= query_db("select * from programminglanguage")

    touslesuser= query_db("select * from user")

    user = query_db('select * from framework')
    one_user = query_db("select * from framework limit 1", one=True)
    return render_template("frameworkform.html", frameworks=user, one_user=one_user, the_title="add new framework", touslesprogramminglanguage=touslesprogramminglanguage, touslesuser=touslesuser)

@app.route("/add_one_build_step", methods=["GET","POST"])
def add_one_build_step():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesframework= query_db("select * from framework")

        one_user = query_db("insert into build_step (framework_id,description) values (:framework_id,:description)",hey)
        user = query_db('select * from build_step')

        return render_template("build_stepform.html", build_steps=user, one_user=one_user, the_title="add new build_step", touslesframework=touslesframework)


    touslesframework= query_db("select * from framework")

    user = query_db('select * from build_step')
    one_user = query_db("select * from build_step limit 1", one=True)
    return render_template("build_stepform.html", build_steps=user, one_user=one_user, the_title="add new build_step", touslesframework=touslesframework)

@app.route("/add_one_hardware", methods=["GET","POST"])
def add_one_hardware():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)

        uploaded_file = request.files['pic']
        if uploaded_file.filename != '':
            uploaded_file.save(os.path.join('static/photos', uploaded_file.filename))

        hey["pic"]=uploaded_file.filename


        touslesuser= query_db("select * from user")

        one_user = query_db("insert into hardware (name,description,pic,user_id) values (:name,:description,:pic,:user_id)",hey)
        user = query_db('select * from hardware')

        return render_template("hardwareform.html", hardwares=user, one_user=one_user, the_title="add new hardware", touslesuser=touslesuser)


    touslesuser= query_db("select * from user")

    user = query_db('select * from hardware')
    one_user = query_db("select * from hardware limit 1", one=True)
    return render_template("hardwareform.html", hardwares=user, one_user=one_user, the_title="add new hardware", touslesuser=touslesuser)

@app.route("/add_one_waypoints", methods=["GET","POST"])
def add_one_waypoints():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesuser= query_db("select * from user")

        one_user = query_db("insert into waypoints (user_id,lat,lon,place_name) values (:user_id,:lat,:lon,:place_name)",hey)
        user = query_db('select * from waypoints')

        return render_template("waypointsform.html", waypointss=user, one_user=one_user, the_title="add new waypoints", touslesuser=touslesuser)


    touslesuser= query_db("select * from user")

    user = query_db('select * from waypoints')
    one_user = query_db("select * from waypoints limit 1", one=True)
    return render_template("waypointsform.html", waypointss=user, one_user=one_user, the_title="add new waypoints", touslesuser=touslesuser)

@app.route("/add_one_emancipation", methods=["GET","POST"])
def add_one_emancipation():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesuser= query_db("select * from user")

        one_user = query_db("insert into emancipation (ligne_de_code,detournement_regles_etablies,user_id) values (:ligne_de_code,:detournement_regles_etablies,:user_id)",hey)
        user = query_db('select * from emancipation')

        return render_template("emancipationform.html", emancipations=user, one_user=one_user, the_title="add new emancipation", touslesuser=touslesuser)


    touslesuser= query_db("select * from user")

    user = query_db('select * from emancipation')
    one_user = query_db("select * from emancipation limit 1", one=True)
    return render_template("emancipationform.html", emancipations=user, one_user=one_user, the_title="add new emancipation", touslesuser=touslesuser)

