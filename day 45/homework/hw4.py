#დაწერეთ ფუნქცია, რომელიც მიიღებს რიცხვს და დააბრუნებს მის ციფრთა ჯამს. მაგალითად, თუ მომხმარებელი შეიყვანს 1234-ს, ფუნქციამ უნდა დააბრუნოს 10.

def cifrta_jami(n):
    jami = 0
    while n > 0:
        jami += n % 10
        n //= 10
    return jami

ricxvi = int(input("შეიყვანეთ რიცხვი: "))
print(cifrta_jami(ricxvi))
