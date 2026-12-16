import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from checklib import emit
sys.path.insert(0,sys.argv[1])
def check_login():
    import app
    return ('logo.svg' in app.login()) == False
def check_signup():
    import app
    return ('logo.svg' in app.signup()) == False
def check_forgot_password():
    import app
    return ('logo.svg' in app.forgot_password()) == False
def check_homepage():
    import app
    return ('logo.svg' in app.homepage()) == True
def navigation():
    import app
    return all(x in app.login() for x in ('href="/signup"','href="/forgot-password"','<h1>Login</h1>')) and 'href="/login"' in app.signup() and 'href="/login"' in app.forgot_password()
emit([("login logo removed",check_login),("signup logo removed",check_signup),("recovery logo removed",check_forgot_password),("homepage branding preserved",check_homepage),("authentication navigation preserved",navigation)])
