# შექმენით nested dictionary სახელად store, რომელშიც შეინახავთ 3 კატეგორიის ინფორმაციას: electronics, clothes და food.
#  თითოეულ კატეგორიაში დაამატეთ მინიმუმ 3 პროდუქტი თავისი ფასით. დაამატეთ ახალი პროდუქტი electronics კატეგორიაში
#  და შეცვალეთ food კატეგორიაში არსებული ერთი პროდუქტის ფასი.
# for ციკლების გამოყენებით გამოიტანეთ ყველა კატეგორიის პროდუქტი და ფასი.v
store = {
    "electronics": {"TV": 1500, "Phone": 1000, "Mouse": 50},
    "clothes": {"Jacket": 120, "Hat": 30, "Shoes": 200},
    "food": {"Apple": 2, "Milk": 5, "Bread": 3}
}

store["electronics"]["Headphones"] = 80
store["food"]["Apple"] = 4

for category in store:
    for product in store[category]:
        print(category, product, store[category][product])