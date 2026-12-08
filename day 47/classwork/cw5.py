#შექმენით ფუნქცია სახელად find_max, რომელსაც გადაეცემა სამი რიცხვი. ფუნქციამ უნდა შეამოწმოს if პირობით რომელი რიცხვია ყველაზე დიდი და დააბრუნოს იგი.
def find_max(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c
print(find_max(10, 25, 15))