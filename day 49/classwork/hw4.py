#შექმენით გლობალური ცვლადი balance, რომლის საწყისი მნიშვნელობა იქნება 1000.
#  შექმენით ფუნქცია, რომელიც მიიღებს თანხას და გლობალური ცვლადის მნიშვნელობას დაამუშავებს ისე, რომ ანგარიშზე თანხა გაიზარდოს. გამოიყენეთ global keyword.
balance = 1000

def add_money(amount):
    global balance
    balance += amount
    return balance

print(add_money(500))