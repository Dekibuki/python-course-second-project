import math

class Ledger:
    def __init__(self, amount, description):
        self.amount = amount
        self.description = description


class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        else:
            return False

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def get_spenditure(self):
        return sum(-item['amount'] for item in self.ledger if item['amount'] < 0)

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, 'Transfer to ' + category.name)
            category.deposit(amount, 'Transfer from ' + self.name)
            return True
        else:
            return False

    def check_funds(self, amount):
        return self.get_balance() >= amount

    def __str__(self):
        string_format = ''
        string_format += f"{self.name:*^30}\n"
        for item in self.ledger:
            string_format += f"{item['description']:<23.23}{float(item['amount']):>7.2f}\n"
        string_format += f"Total: {self.get_balance()}"
        return string_format


def create_spend_chart(categories):
    printage = 'Percentage spent by category\n'
    percentage_by_category = {}

    total_spent = sum(category.get_spenditure() for category in categories)

    max_length = 0
    for category in categories:
        percentage = math.floor((category.get_spenditure() / total_spent * 100) / 10) * 10
        percentage_by_category[category.name] = percentage
        if max_length < len(category.name):
            max_length = len(category.name)

    for percent in range(100, -1, -10):
        printage += f"{percent:>3}|"
        for pbc in percentage_by_category.values():
            if pbc >= percent:
                printage += f"{'o':^3}"
            else:
                printage += f"{' ':^3}"
        printage += ' \n'

    printage += f"{' ':^4}{'':-^{(len(categories) * 3) + 1}}\n"

    for length in range(0, max_length):
        printage += f"{' ':^4}"
        for pbc in percentage_by_category.keys():
            if len(pbc) > length:
                printage += f"{pbc[length]:^3}"
            else:
                printage += f"{' ':^3}"
        if length < max_length - 1:
            printage += ' \n'
        else:
            printage += ' '
    return printage


food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')

clothing = Category('Clothing')
clothing.deposit(500, 'initial deposit')
clothing.withdraw(25.15, 'blouse')
clothing.withdraw(100, 'dress')
print(create_spend_chart([food, clothing]))






