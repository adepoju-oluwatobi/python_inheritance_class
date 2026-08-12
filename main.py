import random

user = {
    "email": "",
    "password": ""
}

print(user)

class InvalidCredentialsError(Exception):
    pass

class RegistrationError(Exception):
    pass

class User:
    def __init__(self, email, password, role):
        self.email = email
        self.password = password
        self.role = role

    def user_details(self):
        print(self.email, self.password, self.role)

class Teacher(User):
    def __init__(self, email, name, password, role, age, subject):
        super().__init__(email, password, role)
        self.name = name
        self.age = age
        self.subject = subject

    def teacher_details(self):
        print(self.name, self.subject, self.age)


class Auth:
    def __init__(self, email, password):
        self.email = email
        self.password = password

    def login(self):
        if self.email != user["email"] and self.password != user["password"]:
            raise InvalidCredentialsError("Invalid email or password!")
        else:
            print("Login successful!", user)

    def register(self) -> None:
        if len(self.password) < 8:
            raise RegistrationError("Password must be 8 characters or more!")
        if self.password == super:
            raise RegistrationError("Password Must contain a capital letter")
        if "@" not in self.email:
            raise RegistrationError("invalid email")
        else:
            access_token = random.randint(1, 10)
            user["email"] = self.email
            user["password"] = self.password
            print(f"Registration successful",
                  {"Email": user["email"],
                   "access_token": access_token})



def main():
    email = input("Enter an Email: ")
    password = input("Enter your password: ")
    auth = Auth(email, password)
    auth.register()
    print(user)

main()