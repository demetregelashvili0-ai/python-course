#5. ტემპერატურის ანალიზი
#დაწერე ფუნქცია temperature_analysis(temps), რომელსაც გადაეცემა ერთი კვირის ტემპერატურების სია. ციკლით დაითვალე რამდენი დღე იყო ცხელი (25+),
#  ზომიერი (10-24) და ცივი (10-ზე ნაკლები) და დააბრუნე სამივე რიცხვი.

def temperature_analysis(temps):
    hot = 0
    warm = 0
    cold = 0

    for temp in temps:
        if temp >= 25:
            hot += 1
        elif temp >= 10:
            warm += 1
        else:
            cold += 1

    return hot, warm, cold


print(temperature_analysis([30, 15, 8, 27, 20, 5, 12]))
