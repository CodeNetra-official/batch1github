def login_function_dummy(username, password):
    if username == "admin" and password == "password":
        return "Login successful!"
    else:
        return "Login failed. Please check your credentials."