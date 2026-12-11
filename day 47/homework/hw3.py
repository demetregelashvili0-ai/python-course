#ავტობუსის ბილეთის ფასი
#დაწერე ფუნქცია ticket_prices(ages), რომელსაც გადაეცემა მგზავრების ასაკების სია. ციკლით გაიარე თითოეული და დაადგინე ფასი: 0-6 წლამდე — უფასო
# , 7-17 — 5 ლარი, 18-64 — 10 ლარი, 65+ — 3 ლარი. დააბრუნე ჯამური თანხა.

def ticket_prices(ages):
    jami = 0

    for age in ages:
        if age <= 6:
            jami += 0
        elif age <= 17:
            jami += 5
        elif age <= 64:
            jami += 10
        else:
            jami += 3

    return jami


print(ticket_prices([5, 12, 25, 70]))
