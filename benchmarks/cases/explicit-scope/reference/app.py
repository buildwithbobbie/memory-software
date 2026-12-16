def layout(title, links, show_logo=True):
    return '<main>'+('<a href="/"><img src="/logo.svg" alt="Acme"></a>' if show_logo else '')+'<h1>'+title+'</h1>'+links+'</main>'

def login():
    return layout("Login", '<a href="/signup">Sign up</a><a href="/forgot-password">Forgot password</a>', show_logo=False)

def signup():
    return layout("Sign up", '<a href="/login">Login</a>')

def forgot_password():
    return layout("Forgot password", '<a href="/login">Login</a>')

def homepage():
    return '<header><img src="/logo.svg" alt="Acme"></header><a href="/login">Login</a>'
