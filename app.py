from flask import Flask, render_template, Response, request
from bootmessages import *
from colorama import Fore
import sys
from math import trunc
import requests

# Self made external subroutines to streamline code and modulise it
from systemMonitor import * # Fetches all subroutines from systemMonitor.py
from colourprint import colprint

app = Flask(__name__)
__name__ = 'main'

# Identify operating system for OS Specific hardware functions.
os_platform = sys.platform # Windows: win32, linux: linux
print("OS platform:", sys.platform)

@app.route('/') 
def index():
    return render_template("index.html") #returns index.html when root url accessed

@app.route('/monitoring') 
def monitoring():
    return render_template("monitoring.html") #returns monitoring.html when /monitoring is accessed

@app.route('/nodes', methods=['GET', 'POST']) # sets up path that can handle post and get requests
def nodes():
    if request.method == 'POST':
        if request.form.get('output1') == 'ON':
            colprint("Fgreen","ON")
            response_status_code = 0
            attempts = 0
            while str(response_status_code) != "200" and attempts < 5:
                attempts+=1
                response = requests.get("http://192.168.137.203:80/on1")
                print(response.status_code)
            if attempts == 5:
                colprint("Bred","Failure: Attempted 5 times to contact node unsuccessfully")
            if response_status_code == 200:
                #success
                #set hoojamaflip to whatsit
                print("yay")
            
        elif  request.form.get('output1') == 'OFF':
            colprint("Fyellow","OFF")
            while str(response_status_code) != "200" and attempts < 5:
                attempts+=1
                response = requests.get("http://192.168.137.203:80/on1")
                print(response.status_code)
            if attempts == 5:
                colprint("Bred","Failure: Attempted 5 times to contact node unsuccessfully")
        else:
            pass # unknown
    elif request.method == 'GET':
        return render_template('nodes.html')
    
    return render_template("nodes.html")

@app.route('/server') 
def server():
    stats = get_system_stats()

    return render_template("server.html",**stats) #passing in the dictionary with the server stats to use in the html

@app.route('/settings') 
def settings():
    return render_template("settings.html")

@app.route('/setup') 
def setup():
    return render_template("setup.html")

@app.route('/test') 
def test():
    return "<p>This is the test page</p>"

@app.route('/418')
def im_a_teapot():
    return Response("I am a teapot 🫖",status=418)

@app.route("/node/<nodefingerprint>/<data>") 
def post(nodefingerprint, data):
    print( f"Node Request: {nodefingerprint}, Post: {data}")
    
    # generate checksum from data here
    checksum_local = 0
    for char in data:
        checksum_local += ord(char)

    checksum_local = 0 # set to 0 for testing purposes whilst I am not sending any data.
    checksum_data = 0 
    if checksum_local == checksum_data:
        return Response(status=200) #Success
    else:
        return Response(status=400) #Client Error


# Planning - https://www.geeksforgeeks.org/python/flask-app-routing/ https://www.geeksforgeeks.org/python/flask-app-routing/
# Can I use POST requests to Flask to send data? I assume I can
'''
@app.route("/user/<username>/post/<post_id>") #this is dynamic so I could do like /node/<nodeip>/<data> right?
def post(username, post_id):
    return f"User: {username}, Post: {post_id}"
    '''

@app.route("/node/<nodeip>/<data>/")
def node_data(nodeip,data):
    print(f"{nodeip} has sent {data}")
    # generate checksum from data here
    checksum_local = 0
    for char in data:
        checksum_local += ord(char)

    checksum_local = 0 # set to 0 for testing purposes whilst I am not sending any data.
    checksum_data = 0 
    if checksum_local == checksum_data:
        return "OK"
    else:
        return "ERROR"

#return url_for("profile", username="alice") redirects to somewhere else

if __name__ == 'main': #ensures that this file is being run directly
    print(startup_image())
    app.run(debug = True, host="0.0.0.0") #hosts to entire LAN, and shows extra debug statements when run
