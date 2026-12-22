#5. შექმენით ფუნქცია, რომელსაც გადაეცემა რიცხვების სია. ფუნქციამ უნდა შექმნას ახალი სია, რომელშიც შეინახავს მხოლოდ ლუწ რიცხვებს და დააბრუნოს ეს სია.
def even_numbers(numbers):
    new_list = []
    for number in numbers:
        if number % 2 == 0:
            new_list.append(number)
    return new_list

print(even_numbers([1, 2, 3, 4, 5, 6, 8]))