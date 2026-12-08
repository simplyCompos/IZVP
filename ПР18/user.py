class User:
    def __init__(self, name, email, city):
        self.name = name
        self.email = email
        self.city = city

    def __str__(self):
        return self.name
