

person = {
    "name": " ",
    "age": 0,
    "gender": " ",
    "type":  " ",
    "race": " ",
}

def get_name():
    global person
    try:
        person["name"] = input("Введите ваше имя: ")
        if person["name"].len() < 1:
            get_name()
    except:
        print("НЕТ")
        get_name()

def get_age():
    global person
    try:
        person["age"] = int(input("Укажите ваш возраст: "))
    except:
        print("НЕТ")
        get_age()

def get_gender():
    global person
    try:
        person["gender"] = input("Укажите ваш пол (муж, жен): ")
        if person["gender"] != "муж" or "жен":
            print("НЕТ")
            get_gender()
    except:
        print("НЕТ")
        get_gender()

def get_type():
    global person
    try:
        person["type"] = input("Выберите персонажа (warrior, mage, orc, elf, dragon): ")
        if person["type"] != "warrior" or "mage" or "orc" or "elf" or "dragon":
            print("НЕТ")
            get_type()
    except:
        print("НЕТ")
        get_type()

def get_race():
    global person
    try:
        if person["type"] == "warrior":
            person["race"] = input("Выберите расу (warrior): ")
        elif person["type"] == "mage":
            person["race"] = input("Выберите расу (mage, chemist): ")
        elif person["type"] == "orc":
            person["race"] = input("Выберите расу (orc, troll, desert orc): ")
        elif person["type"] == "elf":
            person["race"] = input("Выберите расу (elf, dark elf): ")
        elif person["type"] == "dragon":
            person["race"] = input("Выберите расу (dragon, black dragon, green dragon): ")
    except:
        print("НЕТ")
        get_race()

if person["type"] == "dragon" and person["race"] == "dragon":
    print(f"{person['name']}, вы dragon")
    u_health = 10000
    u_damage = 2000
elif person["type"] == "dragon" and person["race"] == "black dragon":
    print(f"{person['name']}, вы black dragon")
    u_health = 10000
    u_damage = 2000
elif person["type"] == "dragon" and person["race"] == "green dragon":
    print(f"{u_name}, вы green dragon")
    u_health = 10000
    u_damage = 2000
elif person["type"] == "warrior" and person["race"] == "warrior":
    print(f"{u_name}, вы warrior")
    if person["gender"] == "муж":
        u_health = 250
        u_damage = 50
    elif person["gender"] == "жен":
        u_health = 150
        u_damage = 40
#Урезаные характеристики, в обмен на доступ к ветки дальнобойного оружия
elif person["type"] == "mage" and person["race"] == "mage":
    print(f"{u_name}, вы mage")
    if person["age"] < 60:
        u_health = 50
        u_damage = 200
    elif person["age"] >= 60:
        u_health = 1
        u_damage = 800
elif person["type"] == "mage" and person["race"] == "chemist":
    print(f"{u_name}, вы chemist")
    u_health = 50
    u_damage = 200

msg = f"""
--------------------------------------------------
Имя: {person['name']}, Возраст: {[person['age']]},
Пол: {person['gender']}, Тип: {person['type']}
--------------------------------------------------
Базовое Здоровье: {u_health}
Базовый Урон: {u_damage}
--------------------------------------------------
"""
print(msg)
