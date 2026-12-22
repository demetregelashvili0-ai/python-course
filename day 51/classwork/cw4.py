#4. შექმენით ფუნქცია, რომელსაც გადაეცემა რიცხვების სია. ფუნქციამ უნდა იპოვოს და დააბრუნოს სიაში არსებული ყველაზე დიდი რიცხვი.
def max_number(numbers):
    biggest = numbers[0]
    for number in numbers:
        if number > biggest:
            biggest = number
    return biggest

print(max_number([5, 12, 3, 25, 8]))