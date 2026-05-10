def login_function_dummy(username, password):
    if username == "admin" and password == "password":
        print("Login successful!")
        return "Login successful!"
    else:
        print("Login failed. Please check your credentials.")
        return "Login failed. Please check your credentials."
    
def stash_function_dummy(data):
    print(f"Data stashed: {data}")
    return f"Data stashed: {data}"