class MyName:
    """Опис класу / Документація"""
    total_names = 0  # Class Variable

    def init(self, name=None) -> None:
        """Ініціалізація класу"""
        raw_name = name if name is not None else self.anonymous_user().name
        if not raw_name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")
        self.name = raw_name.capitalize()
        MyName.total_names += 1
        self.my_id = self.total_names

    @property
    def whoami(self) -> str:
        """Class property: повертаємо ім'я"""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Class property: повертаємо емейл"""
        return self.create_email()

    @property
    def full_name(self) -> str:
        """Властивість full_name у форматі User #<id>: <name> (<email>)"""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain="itcollege.lviv.ua") -> str:
        """Instance method: дозволяє змінювати частину після @"""
        return f"{self.name}@{domain}"

    def name_length(self) -> int:
        """Метод підрахунку кількості букв в імені"""
        return len(self.name)

    def save_to_file(self, filename="05_OOP_first_class/users.txt") -> None:
        """Метод збереження запису про користувача у файл"""
        with open(filename, "a", encoding="utf-8") as file:
            file.write(self.full_name + "\n")

    @classmethod
    def anonymous_user(cls):
        """Class method"""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        """Static method"""
        return f"You say: {message}"


print("Розпочинаємо створювати об'єкти!")

names = ("Bohdan", "Marta", "Demyan", None)
all_names = {name: MyName(name) for name in names}

for name, me in all_names.items():
    print(f"""{">*<"*20}
This is object: {me}
This is object attribute: {me.name} / {me.my_id}
This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
This is {type(me.create_email)} call: {me.create_email("gmail.com")}
This is static {type(MyName.say_hello)} with custom text: {me.say_hello("Привіт від Дем'яна!")}
This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
Full info: {me.full_name} | Довжина імені: {me.name_length()} букв
{"<*>"*20}""")
    me.save_to_file()

print(f"Кількість елементів у списку names: {len(names)}, а створено об'єктів: {MyName.total_names}")

try:
    bad_user = MyName("Demyan123")
except ValueError as e:
    print(f"Перехоплено очікувану помилку валідації: {e}")