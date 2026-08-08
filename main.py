class User:
    def __init__(self, email, password):
        self.email = email
        self.password = password

    def user_details(self):
        print(self.email, self.password)

class Teacher(User):
    def __init__(self, email, name, password, age, subject):
        super().__init__(email, password)
        self.name = name
        self.age = age
        self.subject = subject

    def teacher_details(self):
        print(self.name, self.email, self.password, self.subject, self.age)

teacher = Teacher("k@gmail.com", "Adepoju", "12345", "20", "ICT")
teacher.teacher_details()
teacher.user_details()
