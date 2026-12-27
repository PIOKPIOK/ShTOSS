# Классическая карточная игра штосс, в которую можно сыграть в консоли.
# Примерное время разработки: база 07.05.2026 - 08.05.2026, крупное обновление 12.12.2026 - 25.12.2026

# Идеи:
# Сделать что-то с main()
# ·Взято кредитов
# Сделать отображение статистики
# Добавить файл-договор с требованием поставить галочку при взятии кредита.
# Добавить генерацию различных сумм кредита и процентных ставок.
# Добавить проценты по кредиту.

"""
ЕСЛИ ЧТО
Статистика включает в себя эти данные:

(Количество действий)
·Проведено времени в игре
·Проведено и выиграно игр
·Карт разложено на стол

(Деньги)
·Денег заработано
·Имелось максимально денег на счёте

·Заплачено денег по кредиту
"""

import time, random, json, os, datetime
from json import JSONDecodeError


class Player:
    def __init__(self, name: str, balance: int = 1000, credit_value=0, is_left_kidney_exist=True,
                 is_right_kidney_exist=True, is_soul_exist=True, time_spent: int = 0, current_time_spent: int = 0,
                 games_played: int = 0, games_won:int = 0, cards_laid: int = 0, money_got: int = 0, had_max_money: int = 1000, money_paid: int = 0):
        self.name = name
        self.balance = balance
        self.credit_value = credit_value
        self.is_left_kidney_exist = is_left_kidney_exist
        self.is_right_kidney_exist = is_right_kidney_exist
        self.is_soul_exist = is_soul_exist

        self.rate = None
        self.choice = None

        self.time_spent = time_spent
        self.current_time_spent = current_time_spent
        self.games_played = games_played
        self.games_won = games_won
        self.cards_laid = cards_laid
        self.money_got = money_got
        self.had_max_money = had_max_money
        self.money_paid = money_paid


# Константы
minrate = 10

value_tuple = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A")
value_ext = {"О": "J", "Й": "Q", "Л": "K", "Ф": "A"}
suit_tuple = ("♥", "♦", "♣", "♠")
card_tuple = tuple(value + suit for value in value_tuple for suit in suit_tuple)

allowed_credit_sum = ("100", "200", "300", "400", "500", "800", "1000")

standard_save_file_names_tuple = ("ShTOSS_SAVE_1.json", "ShTOSS_SAVE_2.json", "ShTOSS_SAVE_3.json")

yes_words = ("y", "н", "yes", "yeah", "yep", "да", "ага", "агась")
no_words = ("n", "т", "no", "nuh uh", "нет", "не", "не-а", "нетушки", "нетути")
pay_words = ("p", "з", "pay", "заплатить", "оплатить")

save_sample = {
    "date": "2026-12-17 21:52:47",
    "player_name": "Александра Александровна Щекочихина-Крестовоздвиженская",
    "balance": 1000,
    "credit_value": 0,
    "is_left_kidney_exist": True,
    "is_right_kidney_exist": True,
    "is_soul_exist": True,
    "time_spent": 0,
    "current_time_spent": 0,
    "games_played": 0,
    "games_won": 0,
    "cards_laid": 0,
    "money_got": 0,
    "had_max_money": 1000,
    "money_paid": 0,
    "code": 63057162726
}


# Показ статистики игрока
def show_statistic(player):
    playing_time = player.time_spent + player.current_time_spent
    playing_minutes = int(playing_time / 60)
    playing_seconds = playing_time - playing_minutes * 60

    print("-------------------------- Статистика --------------------------")
    print(f"Наиграно: {playing_minutes} минут и {playing_seconds} секунд.")
    print(f"Количество побед: {player.games_won}/{player.games_played} (≈{round(100 * player.games_won/player.games_played, 2)} %).")
    print(f"Разложено карт: {player.cards_laid}.")
    print(f"Заработано денег: {player.money_got}.")
    print(f"Заплачено денег (по кредитам): {player.money_paid}.")
    print(f"Имелось максимально денег одновременно: {player.had_max_money}")
    print("----------------------------------------------------------------")


# Концовка СДЕЛАТЬ____________________
def say_goodbye():
    print("Спасибо, что прошёл мою игру!\n"
          "Идея о её создании мне пришла после того, как я посетил музей Толстого на ВДНХ 7 мая 2026 года вместе с классом.\n"
          "В музее было много интерактивных экранов с информацией, а на одном из них можно было сыграть в штосс в одиночку.\n"
          "Там изначально давалось 1000 рублей, из которых можно было делать ставки, кратные 100 рублям.\n"
          "Сначала я написал более простой вариант этой игры на школьном ноутбуке, а затем переделал.\n"
          "На этом всё.\n"
          "Играй в нескучные игры!\n"
          "09.05.2026")


# Начитерить денег
def cheat_some_money(player):
    print("Секретный код активирован! Нажимайте (Enter), чтобы добавить деньги.")

    while True:
        ans = input("Добавить денег? ").lower().strip()

        if ans == "q" or ans == "й":
            print("Сматываем удочки...")
            break

        else:
            cheatmoney = int(0.00562 * random.randrange(46, 600) * (1 + random.randrange(1, 100)))

            player.balance += cheatmoney
            print(f"+{cheatmoney} рублей. Баланс - {player.balance} рублей.")


# Ввод суммы ставки [1 шаг]
def enter_rate(player):
    if player.credit_value != 0 and player.balance >= player.credit_value:
        print('Вы можете погасить кредит. Для этого введите "p".')

    while True:
        rate = input(f"Введите сумму ставки (баланс - {player.balance} рублей): ").lower().strip()

        if rate == "gaenuig" or rate == "пфутгшп":
            cheat_some_money(player)
            continue

        elif rate in pay_words and player.credit_value > 0:
            player.balance -= player.credit_value
            player.money_paid += player.credit_value
            player.credit_value = 0

            print("С Вами приятно иметь дело! Долг по кредиту полностью погашен.")
            continue

        try:
            rate = int(rate)
        except ValueError:
            print("‼️ Пожалуйста, введите целое число рублей.")
            continue

        if player.balance < minrate:
            print(
                "Похоже, у Вас денег меньше, чем размер минимальной ставки. Тогда Вам придётся поставить всё, что у вас есть!")
            print(f"Вы готовы поставить {player.balance} рублей? (y/n) ")

            while True:
                ans = input().lower().strip()
                if ans in yes_words:
                    player.rate = player.balance
                    break

        elif rate > player.balance:
            print("‼️ У Вас недостаточно средств.")
            continue

        elif rate < minrate <= player.balance:
            print(f"‼️ Минимальная ставка - {minrate} рублей.")
            continue

        else:
            player.rate = rate
            break

    player.balance -= player.rate


# Ввод номинала карты [2 шаг]
def enter_choice(player):
    suit = random.choice(suit_tuple)

    print("\n"
          "-----------------------------------------------------\n"
          f"2{suit}, 3{suit}, 4{suit}, 5{suit}, 6{suit}, 7{suit}, 8{suit}, 9{suit}, 10{suit}, J{suit}, Q{suit}, K{suit}, A{suit}\n"
          "-----------------------------------------------------\n")

    while True:
        choice = input("Введите номинал карты, на которую вы ставите: ").upper()

        if choice in value_ext:
            choice = value_ext[choice]

        if choice in value_tuple:
            player.choice = choice
            return

        print(f'‼️ Номинала "{choice}" не существует!')
        continue


# Расклад карт и выплата [3 шаг]
def layout_cards(player):
    card_list = list(card_tuple)
    leftcard = ""
    rightcard = ""
    even = 0

    print()
    print(f"▓ {player.rate} рублей на {player.choice} ▓".center(53))
    time.sleep(1)

    while True:
        print(leftcard.rjust(26) + ":" + rightcard)
        time.sleep(0.5)

        if leftcard[:-1] == player.choice:
            print("\n"
                  "К сожалению, Вы проиграли.")
            time.sleep(0.7)
            break

        elif rightcard[:-1] == player.choice:
            player.balance += 2 * player.rate
            player.money_got += player.rate
            player.had_max_money = max(player.had_max_money, player.balance)
            print("\n"
                  "Поздравляю, Вы выиграли!")
            player.games_won += 1
            time.sleep(0.7)
            break

        even += 1

        if even % 2 == 1:
            rightcard = random.choice(card_list)
            card_list.remove(rightcard)

        else:
            leftcard = random.choice(card_list)
            card_list.remove(leftcard)

        player.cards_laid += 1

    print()

    return


# Взятие кредита
# Даёт игроку деньги
def take_credit(player):
    print("Похоже, у Вас кончились деньги...")

    while True:
        ans = input("Желаете ли Вы взять кредит? (y/n) ").lower().strip()

        if ans in no_words:
            print("Вы не сможете продолжить игру без денег!\n")
            continue

        elif ans not in yes_words:
            print("Что-что?\n")
            continue

        elif ans in yes_words:
            print("\n"
                  "--------------------------------------------------------------------------------------\n"
                  " 100 рублей, 200 рублей, 300 рублей, 400 рублей, 500 рублей, 800 рублей, 1000 рублей \n"
                  "--------------------------------------------------------------------------------------\n")

            while True:
                ans = input("На какую сумму Вы возьмёте кредит? ").strip()

                if ans not in allowed_credit_sum:
                    print("‼️ Нельзя взять кредит на такую сумму!")
                    continue

                credit = int(ans)

                ans = input(
                    f"Вы берёте кредит на {credit} рублей и обязуетесь вернуть {int(credit * 1.20)} рублей, согласны? (Y/N) ").lower().strip()

                if ans not in yes_words:
                    print("‼️ Договор отменён.")
                    continue

                else:
                    print("--------------------------КРЕДИТ ОДОБРЕН--------------------------")
                    player.balance += credit
                    player.credit_value = int(credit * 1.20)
                    break

            break


# Выбор имущества на продажу
def pay_off_credit(player):
    print(
        f"У Вас нет денег, чтобы погасить Ваш долг в размере {player.credit_value} рублей... Вам придётся что-нибудь продать!")

    while True:
        ans = input("Что вы нам отдадите? (1 - почку/2 - душу) ")

        if ans == "1":
            player_has_no_kidneys_left = sell_kidney(player)
            if player_has_no_kidneys_left:
                print("У Вас нет почек! Вам надо продать что-то другое!\n")
                continue
            break

        elif ans == "2":
            sell_soul(player)
            break

        else:
            print(f"{player.name}, у Вас нет выбора. Отдайте нам что-то.\n")

    if player.balance < player.credit_value:
        print(
            f"Ваших {player.balance} рублей недостаточно, чтобы с нами расплатиться. Вам придётся продать что-то ещё!")

    minmoney = min(player.balance, player.credit_value)

    player.balance -= minmoney
    player.credit_value -= minmoney


# Продажа почки
# Вырезает у человека почку, если таковы есть
def sell_kidney(player):
    # Если нет почек - сказать об этом
    if not player.is_left_kidney_exist and not player.is_right_kidney_exist:
        return True

    # Определить почку
    if player.is_left_kidney_exist and player.is_right_kidney_exist:
        while True:
            ans = input("Какую почку Вы нам отдадите? (1 - левую/2 - правую) ")
            if ans not in ("1", "2"):
                print("Ещё раз.\n")
                continue
            kidney = "левая" if ans == "1" else "правая"
            break

    elif player.is_left_kidney_exist:
        kidney = "левая"
    else:
        kidney = "правая"

    # Вырезать почку
    if kidney == "левая":
        player.is_left_kidney_exist = False
    elif kidney == "правая":
        player.is_right_kidney_exist = False

    input("Отлично! Мы готовы провести операцию. Пожалуйста, пройдёмте со мной в операционную. ")
    for _ in range(10):
        print(".", end="")
        time.sleep(0.25)
    print()

    player.balance += 500
    print(f"С пробуждением! Ваша {kidney} почка была вырезана.\n"
          "Вычитывая оплату медикам... Вам остаётся 500 рублей!\n")

    time.sleep(1)


# Продажа души
def sell_soul(player):
    input("Прекрасно! Мы готовы извлечь Вашу душу. Пожалуйста, пройдёмте со мной в комнату для экзорцизма. ")
    for _ in range(10):
        print(".", end="")
        time.sleep(0.25)
    print()

    print("Это не будет больно.")
    time.sleep(0.5)

    extract_soul(player)

    player.is_soul_exist = False
    player.balance += 2000

    time.sleep(1)

    print("Спасибо, что продали нам Вашу душу! Вот ваши 2000 рублей.\n"
          "Ваша душа была извлечена. Теперь-то Вы сможете погасить долг!")


# Извлечение души
def extract_soul(player):
    leng = 13
    inden = (leng - 1) // 2
    amount_6 = 0

    player_sym = player.name[-1]

    while True:

        if amount_6 == 0:
            for _ in range(3):
                print()
                print(" " * (inden) + player_sym, end="")
                time.sleep(0.25)

        elif amount_6 == inden:
            print()
            print("6" * leng)
            time.sleep(1)
            break

        else:
            gates = []
            gates += ["6" for _ in range(amount_6)]
            gates += [" " for _ in range(leng - 2 * (amount_6))]
            gates += ["6" for _ in range(amount_6)]

            i1 = amount_6 + 1
            i2 = inden
            i3 = leng - 2 - amount_6

            order = tuple(range(i2, i3 + 1)) + tuple(range(i3, i1 - 1, -1))[1:-1] + tuple(range(i1, i2))

            for _ in range(amount_6 + 2):

                for index in order:
                    print()
                    way = gates[:]
                    way[index] = player_sym
                    print("".join(way), end="")
                    time.sleep(0.25)

                if random.randint(1, 6) == 1:
                    print(" ДЪЕХАХАХА!", end="")
                    break

        amount_6 += 1


# Поиск валидных сохранений
# Выдаёт отсортированный по датам список названий сохранений правильного формата, удаляет битые сохранения
def get_good_saves_list():
    list_of_dates = []  # Список кортежей типа (дата, имя файла)

    for file_name in standard_save_file_names_tuple:
        file_is_broken = False

        # Проверяем, существуют ли файл с названием из базы; не содержат ли он ошибки формата.
        try:
            with open(file_name, "r", encoding="utf-8") as f:
                date = json.load(f)["date"]
                list_of_dates.append((date, file_name))

        except (JSONDecodeError, KeyError, TypeError):
            print(f"‼️ Файл \"{file_name}\" повреждён (скорее всего его кто-то изменил вручную).")
            delete_save_file(file_name)
            continue

        except FileNotFoundError:
            continue

        # Проверяем наличие всех ключей и правильность формата параметров.
        try:
            with open(file_name, "r", encoding="utf-8") as f:
                data = json.load(f)

            for key, value in save_sample.items():
                if type(data[key]) != type(value):
                    file_is_broken = True
                    break

            if file_is_broken:
                print(
                    f"‼️ В файле \"{file_name}\" найден неверный формат данных (скорее всего кто-то изменил его вручную).")
                delete_save_file(file_name)
                continue

        except KeyError:
            print(f"‼️ В файле \"{file_name}\" не хватает параметров (скорее всего кто-то изменил его вручную).")
            delete_save_file(file_name)
            continue

        # Проверяем, менял ли кто-либо значения параметров сохранения.
        file_is_broken = False
        with open(file_name, "r", encoding="utf-8") as f:
            data = json.load(f)

            if calculate_code(data) != data["code"]:
                print(f"‼️ В файле \"{file_name}\" найдено несоответствие проверочного кода. Попался, мамкин хакер!")
                file_is_broken = True
                continue

        if file_is_broken:
            delete_save_file(file_name)

    list_of_dates.sort()
    return [tup[-1] for tup in list_of_dates]


# Удаление файла сохранения
# Навсегда удаляет сохранение и пишет об этом игроку
def delete_save_file(file_name):
    os.remove(file_name)
    print(f'🗑️ Файл "{file_name}" успешно удалён.')


# Определение подходящего имени сохранения
# Отдаёт имя файла, необходимое, чтобы сохраниться или загрузиться
def get_save_name(command):
    file_names = get_good_saves_list()

    if not file_names:
        return "ShTOSS_SAVE_1.json"

    if command == "load":
        return file_names[-1]

    if command == "save":
        list_of_unused_file_names = sorted(set(standard_save_file_names_tuple) - set(file_names))
        if list_of_unused_file_names:
            return list_of_unused_file_names[0]
        else:
            return file_names[0]


# Создание новой игры
# Отдаёт объект класса Player
def create_new_player():
    # Ввод имени
    while True:
        name = input("Введите Ваше имя: ")

        if not (0 < len(name) < 56):
            print("‼️ Имя должно быть не короче одного и не длиннее пятидесяти пяти символов.")
            continue

        if not set(let for let in name if let.isalpha()):
            print("‼️ В имени должна быть хотя бы одна буква.")
            continue

        st = set(let for let in name if not let.isalpha())
        if st - {" ", "-", "_"} != set():
            print('‼️ В имени не должно быть знаков, кроме этих: " ", "_", "-"')
            continue

        return Player(name=name)


# Справка по игре
# Приветствует игрока и предлагает ему ознакомиться с правилами
def show_info(player):
    print(f"{player.name}, добро пожаловать в карточную игру Штосс!")

    print("Показать правила? (y/n) ", end="")

    while True:
        ans = input().lower().strip()
        if ans in no_words:
            print("Хорошо, тогда переходим сразу к игре!")
            return None
        elif ans in yes_words:
            break
        else:
            print("Что-что?")

    input("""Хорошо. Нажимайте (Enter), чтобы листать страницы вперёд.
""")
    input("""|-----------------Правила игры-----------------|
> Ваша задача - угадать какая карта (точнее её номинал) выпадет в правой стопке.
> Когда Вы выберете карту и поставите деньги, я начну поочерёдно выкладывать карты из колоды,
формирую две стопки. Первая карта идёт в правую стопку.
> Если карта с указанным Вами номиналом выпадет первой в правой колоде, то Ваша ставка возвра-
щается Вам в двойном размере, а если нет, то ставка сгорает.
""")
    input("""|-----------------Управление-----------------|
> Все команды нужно вводить с клавиатуры, а затем нажать (Enter).
> Язык вводимых команд не важен. Можно писать как английскими, так и русскими буквами.
> Регистр вводимых команд не важен. Можно писать как строчными, так и прописными буквами.
""")
    input("""|-----------------Прочее-----------------|
> Игра сохраняется автоматически.
> Не пытайтесь изменить содержимое файлов сохранения. Это может сломать игру.
""")
    input(f"Ну что, {player.name}, готовы к игре?")


# Загрузка данных из файла сохранения
# Отдаёт объект класса Player с аттрибутами, загруженными из файла
def load_player():
    file_name = get_save_name("load")

    with open(file_name, "r", encoding="utf8") as f:
        data = json.load(f)

    player = Player(name=data["player_name"], balance=data["balance"], credit_value=data["credit_value"],
                    is_left_kidney_exist=data["is_left_kidney_exist"],
                    is_right_kidney_exist=data["is_right_kidney_exist"],
                    is_soul_exist=data["is_soul_exist"],
                    time_spent=data["time_spent"] + data["current_time_spent"],
                    current_time_spent=0, games_played=data["games_played"], games_won=data["games_won"], cards_laid=data["cards_laid"],
                    money_got=data["money_got"], had_max_money=data["had_max_money"], money_paid=data["money_paid"])

    print(f'📖 Игра загружена: {file_name[:-5]} ({data["date"][:-3]})')

    return player


# Сохранение игры
def save_game(player):
    file_name = get_save_name("save")

    date = str(datetime.datetime.now())[:-7]

    save_file = {
        "date": date,
        "player_name": player.name,
        "balance": player.balance,
        "credit_value": player.credit_value,
        "is_left_kidney_exist": player.is_left_kidney_exist,
        "is_right_kidney_exist": player.is_right_kidney_exist,
        "is_soul_exist": player.is_soul_exist,
        "time_spent": player.time_spent,
        "current_time_spent": int(time.time() - time1),
        "games_played": player.games_played,
        "games_won": player.games_won,
        "cards_laid": player.cards_laid,
        "money_got": player.money_got,
        "had_max_money": player.had_max_money,
        "money_paid": player.money_paid,

        "code": calculate_code(player_to_dict(player, date))
    }

    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(save_file, f, ensure_ascii=False, indent=4)
    print(f"💾 Игра сохранена: {file_name[:-5]}")


# Проверка правильности кода
# Возвращает True или False, если код в файле соответствует формуле
def calculate_code(data):
    code1 = sum(ord(let) for let in data["date"])
    code2 = sum(ord(let) for let in data["player_name"])
    code3 = (data["balance"] + 1) * 4235637
    code4 = (data["credit_value"] + 1) * 512542
    code5 = (data["is_left_kidney_exist"] + 1) * 43242
    code6 = (data["is_right_kidney_exist"] + 1) * 512161
    code7 = (data["is_soul_exist"] + 1) * 682591
    code13 = (data["time_spent"] + 1) * 5123290
    code14 = (data["current_time_spent"] + 1) * 256171
    code8 = (data["games_played"] + 1) * 724425
    code15 = (data["games_won"] + 1) * 1067482
    code9 = (data["cards_laid"] + 1) * 13672453
    code10 = (data["money_got"] + 1) * 13161
    code11 = (data["had_max_money"] + 1) * 359823
    code12 = (data["money_paid"] + 1) * 534067

    return sum((code1, code2, code3, code4, code5, code6, code7, code8, code9, code10, code11, code12, code13, code14, code15))


# Переводчик Player в словарь
# Отдаёт словарь, собранный из данных игрока
def player_to_dict(player, date):
    return {
        "date": date,
        "player_name": player.name,
        "balance": player.balance,
        "credit_value": player.credit_value,
        "is_left_kidney_exist": player.is_left_kidney_exist,
        "is_right_kidney_exist": player.is_right_kidney_exist,
        "is_soul_exist": player.is_soul_exist,
        "time_spent": player.time_spent,
        "current_time_spent": player.current_time_spent,
        "games_played": player.games_played,
        "games_won": player.games_won,
        "cards_laid": player.cards_laid,
        "money_got": player.money_got,
        "had_max_money": player.had_max_money,
        "money_paid": player.money_paid,
    }


# База-цикл
def main(player):
    while True:
        try:
            # Основная игра
            while player.balance > 0:
                enter_rate(player)
                enter_choice(player)
                layout_cards(player)

                player.games_played += 1
                save_game(player)

            # Банкротство. Взятие кредита или оплата кредита не деньгами
            if not player.is_soul_exist:
                input("Это конец.")
                break

            if player.credit_value == 0:
                take_credit(player)
            else:
                pay_off_credit(player)

            save_game(player)

        except KeyboardInterrupt:
            print("\nВы уверены, что хотите выйти? Несохранённые данные будут утеряны. (y/n) ")
            while True:
                try:
                    ans = input().lower().strip()
                    if ans in yes_words:
                        return
                    elif ans in no_words:
                        break
                    else:
                        print("Что-что?")

                except KeyboardInterrupt:
                    continue

            continue


if __name__ == "__main__":

    # Начало отсчёта времени
    time1 = time.time()

    # Создать новую игру, если сохранений нет
    if not get_good_saves_list():
        # Создание игрока
        player1 = create_new_player()

        # Отображение информации
        show_info(player1)

        # Сохранение
        save_game(player1)

    # Загрузить игру, если сохранения есть
    else:
        player1 = load_player()

    # Запустить игру
    main(player1)
