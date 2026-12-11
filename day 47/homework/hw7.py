#7. კალათის ჯამური ღირებულება ფასდაკლებით
#დაწერე ფუნქცია cart_total(prices), რომელიც ციკლით გაივლის ნივთების ფასებს და თითოეულს უმატებს 
# ფასდაკლებას: 100₾-ზე მეტ ნივთზე — 10%, 50-100₾ — 5%, 50₾-ზე ნაკლებზე — ფასდაკლება არ არის. დააბრუნე ჯამი ფასდაკლებების გათვალისწინებით.

def cart_total(prices):
    jami = 0

    for price in prices:
        if price > 100:
            jami += price * 0.9
        elif price >= 50:
            jami += price * 0.95
        else:
            jami += price

    return jami


print(cart_total([120, 80, 30, 40]))
