#შექმენით გლობალური ცვლადი money, რომლის საწყისი მნიშვნელობა იქნება 500. 
# შექმენით ფუნქცია, რომელიც მიიღებს თანხას და გლობალური ცვლადის მნიშვნელობას შეამცირებს მიღებული თანხით. გამოიყენეთ global keyword.
money = 500
def more_money(money2):
    global money
    money -= money2
    
more_money(200)

print(money)