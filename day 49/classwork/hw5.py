#შექმენით გლობალური ცვლადი counter, რომლის საწყისი მნიშვნელობა იქნება 0. შექმენით ფუნქცია, რომელიც ყოველ გამოძახებაზე გაზრდის counter-ის მნიშვნელობას 1-ით.
#  ფუნქცია გამოიძახეთ რამდენჯერმე და ყოველი გამოძახების შემდეგ გამოიტანეთ მისი მნიშვნელობა.
counter = 0

def increase_counter():
    global counter
    counter += 1
    print(counter)

increase_counter()
increase_counter()
increase_counter()
increase_counter()
increase_counter()