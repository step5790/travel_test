from flask import Flask, render_template, request, jsonify, session, redirect
import x
import uuid
import time
from flask_session import Session

from icecream import ic # library from icecream, not using flush=True anymore, for debugging in terminal
ic.configureOutput(prefix=f'----- | ', includeContext=True) # you can see in terminal

app = Flask(__name__)

######## for flask session
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

# get /users
# get /users/1
# post /users
# patch /users/1
# delete /users/1

########################### ROUTE SIGNUP
@app.get("/signup")
def show_signup():
    try:
        user = session.get("user", "")
        return render_template("page_signup.html", user=user)
    
    except Exception as ex:
        ic(ex)
        return "ups...", 500

############################ CREATE USER
@app.post("/api-create-user")
def api_create_user():
    try:
        user_first_name = x.validate_user_first_name()
    except Exception as ex:
        ic(ex)
        if "company_exception_user_first_name" in str(ex):
            ___tip = render_template("___tip.html")
            return f"""<browser mix-update="#tooltip">{tip}</browser> """

        return "ups", 500
    
    finally:
        if "cursor" in locals(): cursor.close()
        if "cursor" in locals(): db.close()