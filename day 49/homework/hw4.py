#შექმენით გლობალური ცვლადი score, რომლის საწყისი მნიშვნელობა იქნება 50.
#  შექმენით ფუნქცია, რომელიც მიიღებს ქულას და გლობალურ ცვლადს ამ რაოდენობით გაზრდის. გამოიყენეთ global keyword.
score = 50

def increase_score(points):
    global score
    score += points

increase_score(10)

print(score)  