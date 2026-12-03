#3.დაწერე ფუნქცია რომელიც აბრუნებს სამი რიცხვიდან ყველაზე დიდის (არ გამოიყენო max-ი)
def didi(a, b, c):
    if a > b and a > c:
        print(a)
    elif b > a and b > c:
        print(b)
    else:
        print(c)

didi(10, 25, 15)