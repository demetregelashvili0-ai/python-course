#დაწერეთ ფუნქცია, რომელიც მიიღებს რიცხვს და დააბრუნებს მის ფაქტორიალს. მაგალითად, 5-ის ფაქტორიალია 120.
def faktoriali(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * faktoriali(n - 1)

# მაგალითი
print(faktoriali(5))
