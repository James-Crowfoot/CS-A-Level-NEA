from flask import Flask, render_template, Response
from bootmessages import *
from colorama import Fore
import sys
import psutil
from math import trunc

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

@app.route('/nodes') 
def nodes():
    return render_template("nodes.html")

@app.route('/server') 
def server():
    # Placeholder fallback values 
    cpu_temp = 00 # mmmmmm crispy fresh
    ram_usage = 00 #100%!!! take that sam altman, I paid for the whole ram, I will use the whole ram
    ram_total = 0
    ram_percent = 0
    
    ram = psutil.virtual_memory()
    ram_percent = ram.percent
    print(ram.used)
    ram_usage = round(ram.used / (10**9), 2) #convert to gigabytes
    ram_total = trunc(((ram.used / ram.percent)*100)/(10**9)) # calculate 1% of total ram and multiply by 100 to get a roughly the total ram, then converts to GB
    ram_usage = round(ram_usage/(10**9),2) #converts ram to gigabytes and rounds to 2 decimal places
    

    #FInd CPU Temp method for windows?
    
    stats = {
    'cpu_temp': cpu_temp,
    'ram_usage': ram_usage,
    'ram_total': ram_total,
    'ram_percent': ram_percent,
    }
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
    app.run(debug = True)
