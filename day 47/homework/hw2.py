# მარტივი რიცხვების გაფილტვრა
#დაწერე ფუნქცია find_primes(numbers), რომელიც სიაში შემომავალი რიცხვებიდან თითოეულისთვის (ციკლით) ამოწმებს არის თუ არა მარტივი 
# (მეორე, შიდა ციკლით გამყოფებზე შემოწმებით) და აბრუნებს მხოლოდ მარტივი რიცხვების ახალ სიას.


def find_primes(numbers):
    primes = []

    for n in numbers:
        if n > 1:
            martivi = True

            for i in range(2, n):
                if n % i == 0:
                    martivi = False
                    break

            if martivi:
                primes.append(n)

    return primes


print(find_primes([2, 3, 4, 5, 6, 7, 8, 9, 11]))
