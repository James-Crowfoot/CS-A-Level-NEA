from flask import Flask, render_template

app = Flask(__name__)
__name__ = 'main'

@app.route('/') #route that returns below text when root url is accessed. so the /index.html essentially
def hello_world():
    return render_template("index.html")


@app.route('/test/') #route that returns below text when root url is accessed. so the /index.html essentially
def test():
    return "<p>This is the test page</p>"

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
    app.run(debug = True)
