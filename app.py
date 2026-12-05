# Flask is Web framework 
# Load HTML files from templates/
from flask import Flask, render_template, session, request, redirect, url_for

# Markup marks HTML as safe, so Jinja renders it instead of escaping it
from markupsafe import Markup

import json
import os

# Connect Flask to database
from flask_sqlalchemy import SQLAlchemy

# Create Flask app
app = Flask(__name__)

# for interactive game
app.config["SECRET_KEY"] = "dev-key-change-later"

# Database is SQLite file
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///pythonistas_blog.db"

# Connect SQLAlchemy to app
db = SQLAlchemy(app)

# Example model for now to test if database works
class BlogPost(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    body = db.Column(db.Text, nullable=False)

# Runs when homepage is visited
@app.route("/")
def index():
    return render_template("index.html")

# runs when developers tab is visited
@app.route("/developers")
def developers():
    return render_template("developers.html")

# runs when 'music reviews' tab is visited
@app.route("/music-reviews")
def music_reviews():
    return render_template("music_reviews.html")

# runs when 'red velvet' link is visited
@app.route("/red-velvet")
def red_velvet():
    return render_template("red_velvet.html")

# runs when 'happiness_beNatural' link is visited
@app.route('/happiness_beNatural')
def happiness_beNatural():
    return render_template('happiness_beNatural.html')

# runs when 'ice_cream_cake' link is visited
@app.route('/ice_cream_cake')
def ice_cream_cake():
    return render_template('ice_cream_cake.html')

# runs when 'the_red' link is visited
@app.route('/the_red')
def the_red():
    return render_template('the_red.html')

# runs when 'the_velvet' link is visited
@app.route('/the_velvet')
def the_velvet():
    return render_template('the_velvet.html')

# runs when 'russian_roulette' link is visited
@app.route('/russian_roulette')
def russian_roulette():
    return render_template('russian_roulette.html')

# runs when 'rookie' link is visited
@app.route('/rookie')
def rookie():
    return render_template('rookie.html')

# runs when 'the_red_summer' link is visited
@app.route('/the_red_summer')
def the_red_summer():
    return render_template('the_red_summer.html')

# runs when 'perfect_velvet' link is visited
@app.route('/perfect_velvet')
def perfect_velvet():
    return render_template('perfect_velvet.html')

# runs when 'the_perfect_red_velvet' link is visited
@app.route('/the_perfect_red_velvet')
def the_perfect_red_velvet():
    return render_template('the_perfect_red_velvet.html')

# runs when 'cookie_jar' link is visited
@app.route('/cookie_jar')
def cookie_jar():
    return render_template('cookie_jar.html')

# runs when 'rbb' link is visited
@app.route('/rbb')
def rbb():
    return render_template('rbb.html')

# runs when 'finale' link is visited
@app.route('/finale')
def finale():
    return render_template('finale.html')

# runs when 'queendom' link is visited
@app.route('/queendom')
def queendom():
    return render_template('queendom.html')

# runs when 'feel_my_rhythm' link is visited
@app.route('/feel_my_rhythm')
def feel_my_rhythm():
    return render_template('feel_my_rhythm.html')

# runs when 'birthday' link is visited
@app.route('/birthday')
def birthday():
    return render_template('birthday.html')

# runs when 'chill_kill' link is visited
@app.route('/chill_kill')
def chill_kill():
    return render_template('chill_kill.html')

# runs when 'cosmic' link is visited
@app.route('/cosmic')
def cosmic():
    return render_template('cosmic.html')

# runs when 'velvet_summer' link is visited
@app.route('/velvet_summer')
def velvet_summer():
    return render_template('velvet_summer.html')

# runs when 'enhypen' link is visited
@app.route("/enhypen")
def enhypen():
    return render_template("enhypen.html")

# runs when 'day_one' link is visited
@app.route("/day_one")
def day_one():
    return render_template("day_one.html")

# runs when 'carnival' link is visited
@app.route("/carnival")
def carnival():
    return render_template("carnival.html")

# runs when 'answer' link is visited
@app.route("/answer")
def answer():
    return render_template("answer.html")

# runs when 'dark_blood' link is visited
@app.route("/dark_blood")
def dark_blood():
    return render_template("dark_blood.html")

# runs when 'orange_blood' link is visited
@app.route("/orange_blood")
def orange_blood():
    return render_template("orange_blood.html")

# runs when 'memorabilia' link is visited
@app.route("/memorabilia")
def memorabilia():
    return render_template("memorabilia.html")

# runs when 'untold' link is visited
@app.route("/untold")
def untold():
    return render_template("untold.html")

# runs when 'daydream' link is visited
@app.route("/daydream")
def daydream():
    return render_template("daydream.html")

# runs when 'desire' link is visited
@app.route("/desire")
def desire():
    return render_template("desire.html")

# runs when 'vanish' link is visited
@app.route("/vanish")
def vanish():
    return render_template("vanish.html")

# runs when 'bliss' link is visited
@app.route("/bliss")
def bliss():
    return render_template("bliss.html")

# runs when 'parallel_world' link is visited
@app.route("/parallel_world")
def parallel_world():
    return render_template("parallel_world.html")

# runs when 'ive' link is visited
@app.route("/ive")
def ive():
    return render_template("ive.html")

# runs when 'eleven' link is visited
@app.route('/eleven')
def eleven():
    return render_template('eleven.html')

# runs when 'love_dive' link is visited
@app.route('/love_dive')
def love_dive():
    return render_template('love_dive.html')

# runs when 'after_like' link is visited
@app.route('/after_like')
def after_like():
    return render_template('after_like.html')

# runs when 'i_ve' link is visited
@app.route('/i_ve')
def i_ve():
    return render_template('i_ve.html')

# runs when 'mine' link is visited
@app.route('/mine')
def mine():
    return render_template('mine.html')

# runs when 'switch' link is visited
@app.route('/switch')
def switch():
    return render_template('switch.html')

# runs when 'empathy' link is visited
@app.route('/empathy')
def empathy():
    return render_template('empathy.html')

# runs when 'secret' link is visited
@app.route('/secret')
def secret():
    return render_template('secret.html')

# runs when 'revive' link is visited
@app.route('/revive')
def revive():
    return render_template('revive.html')

# runs when 'looks_can_kill' link is visited
@app.route('/looks_can_kill')
def looks_can_kill():
    return render_template('looks_can_kill.html')

# runs when 'fashion reviews' tab is visited
@app.route("/fashion-reviews")
def fashion_reviews():
    return render_template("fashion_reviews.html")

# decides if player has everything the hotspot requires
def has_all(flags, requires):
    if requires is None:        # no requirement
        return True             # always allowed
    if isinstance(requires, str):  # if req is str, wrap in list 
        requires = [requires]
    for flag in requires:       # for every required flag
        if flag not in flags:   # check if a requirement is missing
            return False
    return True

# the three ingredients, in the order the top bar lists them
INGREDIENTS = ["whisker", "bell", "jewel"]

# builds the top bar sentence from whichever ingredients are still missing
def ingredient_text(flags):
    missing = []
    for item in INGREDIENTS:
        if item not in flags:
            missing.append(f"<strong>{item}</strong>")

    if len(missing) == 0:
        return "You have all of the ingredients."
    if len(missing) == 1:
        items = missing[0]                                   # the bell
    elif len(missing) == 2:
        items = f"{missing[0]} and {missing[1]}"             # the whisker and bell
    else:
        items = ", ".join(missing[:-1]) + ", and " + missing[-1]   # the whisker, bell, and jewel

    return Markup(f"You need to find the {items}.")

# clear all player's game progress
def reset_game():
    session.pop("scene", None)
    session.pop("look_text", None)
    session.pop("flags", None)
    session.pop("popup", None)
    session.pop("used", None)

# runs when someone visits /mysterious-castle
# route accepts form submissions
@app.route("/mysterious-castle", methods=["GET", "POST"])
def play():
    scene_id = session.get("scene", "castle_exterior")  # grabs scene id, default: castle_exterior
    path = os.path.join(app.root_path, "interactive", "scenes.json")    # full path to json file
    with open(path, encoding="utf-8") as f:
        scenes = json.load(f)   # store json text as python dict
    scene = scenes[scene_id]    # grabs scene's data (name, dialogue, hotspots)

    # POST: a button was clicked -> update the game state, then redirect
    if request.method == "POST":
        clicked_id = request.form.get("hotspot")
        flags = session.get("flags", [])
        message = None

        # remember every hotspot the player has clicked, so its real label can be shown
        # (scene id is included because ids like kitchen_door repeat across scenes)
        used = session.get("used", [])
        used_key = f"{scene_id}/{clicked_id}"
        if used_key not in used:
            used.append(used_key)
        session["used"] = used

        for hotspot in scene["hotspots"]:
            if hotspot["id"] == clicked_id:
                requires = hotspot.get("requires")
                gives = hotspot.get("gives")

                if gives and gives in flags:
                    message = hotspot.get("done_text")
                elif not has_all(flags, requires):
                    message = hotspot.get("not_yet_text")
                else:
                    if gives:
                        flags.append(gives)
                    if hotspot.get("popup"):            # one-time image (recipe, key, ingredients)
                        session["popup"] = hotspot["popup"]
                    if hotspot["type"] == "exit":
                        session["scene"] = hotspot["target"]
                    message = hotspot.get("text")
        
        if message:
            session["look_text"] = message
        session["flags"] = flags
        return redirect(url_for("play"))

    # GET: draw the page -> decide which hotspots the player can see
    flags = session.get("flags", [])
    visible_hotspots = []

    for hotspot in scene["hotspots"]:
        # hidden: only show when player has everything required to SEE it
        # (show_requires if the hotspot has one, otherwise its normal requires)
        show_req = hotspot.get("show_requires", hotspot.get("requires"))
        if hotspot.get("hidden") and not has_all(flags, show_req):
            continue
        # hide_when_done: stop showing when its flag has been given
        if hotspot.get("hide_when_done") and hotspot.get("gives") in flags:
            continue
        visible_hotspots.append(hotspot)

    # a pop-up image shows once, then is removed
    # (read BEFORE the alt check below, so the alt can wait until the pop-up is closed)
    popup = session.pop("popup", None)

    # pick the default image and line; alt_dialogue overrides them if the requirements are met
    #        but not while a pop-up is showing, so the reveal happens after it's clicked away
    image = scene.get("image")
    default_dialogue = scene["dialogue"]
    alt = scene.get("alt_dialogue")
    if alt and has_all(flags, alt["requires"]) and not popup:
        default_dialogue = alt["text"]
        if alt.get("image"):        # only swap the image if the alt has one
            image = alt["image"]

    # first room with sleeping people: show the sleeper line once, then remember it
    # (skipped if a click message is showing, so the line isn't used up unseen)
    if scene.get("first_sleeper_text") and "saw_sleepers" not in flags and "look_text" not in session:
        default_dialogue = scene["first_sleeper_text"]
        flags.append("saw_sleepers")
        session["flags"] = flags        # save it, or it's lost when this request ends

    # a click message (look_text) overrides the default, and is removed after showing once
    dialogue = session.pop("look_text", default_dialogue)

    # top bar: ingredients left to find, from reading the recipe until the cauldron is found
    top_text = None
    if "read_recipe" in flags and "found_cauldron" not in flags:
        top_text = ingredient_text(flags)

    # hotspots the player has clicked at least once (for ??? labels)
    used = session.get("used", [])

    return render_template("castle.html", scene=scene, scene_id=scene_id, dialogue=dialogue,
                            image=image, hotspots=visible_hotspots, flags=flags,
                            popup=popup, top_text=top_text, used=used)

# play again: resets progress & starts over
@app.route("/mysterious-castle/restart")
def restart():
    reset_game()
    return redirect(url_for("play"))

# resets progress, leaves game, goes to blog home page
@app.route("/mysterious-castle/home")
def leave_castle():
    reset_game()
    return redirect(url_for("index"))

# NEEDS to stay at BOTTOM of file
# Runs when file is started with "python app.py"
if __name__ == "__main__":
    with app.app_context(): # Need app context for database commands
        db.create_all() # Creates pythonistas_blog.db and any other tables
    app.run(debug=True) # Will auto reload when changes are saved
