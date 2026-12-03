# შექმენით nested dictionary სახელად player, რომელშიც შეინახავთ მოთამაშის ინფორმაციას. მას უნდა ჰქონდეს profile, stats და inventory ობიექტები.
#  profile-ში შეინახეთ სახელი და ქვეყანა, stats-ში level და score, ხოლო inventory-ში 3 ნივთი. შეცვალეთ მოთამაშის score, level და inventory-ში ერთ-ერთი ნივთი. 
# საბოლოოდ გამოიტანეთ განახლებული dictionary.
player = {
    "profile": {
        "name": "Demetre",
        "country": "Georgia"
    },
    "stats": {
        "level": 10,
        "score": 500
    },
    "inventory": {
        "item1": "Sword",
        "item2": "Shield",
        "item3": "Bow"
    }
}

player["stats"]["score"] = 1000
player["stats"]["level"] = 20
player["inventory"]["item2"] = "Mace"

print(player)