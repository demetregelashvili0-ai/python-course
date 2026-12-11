#. პაროლების სია — სისუსტის შემოწმება
#დაწერე ფუნქცია check_passwords(password_list), რომელიც ციკლით გაივლის პაროლების სიას და თითოეულისთვის (if/elif/else-ით) დაბეჭდავს: "სუსტია" 
# (8 სიმბოლოზე ნაკლები), "საშუალოა" (8+ სიმბოლო, მაგრამ ციფრი არ აქვს), ან "ძლიერია" (8+ სიმბოლო და ციფრიც აქვს).


def check_passwords(password_list):
    for password in password_list:
        cifri = False

        for i in password:
            if i.isdigit():
                cifri = True

        if len(password) < 8:
            print("სუსტია")
        elif cifri == False:
            print("საშუალოა")
        else:
            print("ძლიერია")


check_passwords(["abc", "abcdefgh", "abc123456"])
