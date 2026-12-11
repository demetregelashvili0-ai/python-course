#1. ნიშნების საშუალო და შეფასება
#დაწერე ფუნქცია grade_report(scores), რომელიც იღებს ნიშნების სიას. ციკლით გაიარე ყველა ნიშანი და დაითვალე ჯამი;
#ბოლოს, საშუალოს მიხედვით დააბრუნე შეფასება: 91+ "A", 81-90 "B", 71-80 "C", 70-ზე ნაკლები "F".

def grade_report(scores):
    jami = 0

    for i in scores:
        jami += i

    average = jami / len(scores)

    if average >= 91:
        return "A"
    elif average >= 81:
        return "B"
    elif average >= 71:
        return "C"
    else:
        return "F"


print(grade_report([85, 90, 95]))
