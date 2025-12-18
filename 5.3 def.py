import random
def generate_number():
    return random.randint(1, 100)
def play_game():
    secret_number = generate_number()
    attempts = 0
    print("بازي حدس عدد")
    print("من يک عدد بين 1تا100انتخاب کردم")

    while True:
        guess =int(input("حدس خود را وارد کنيد:"))
        attempts += 1

        if guess < secret_number:
            print("عدد بزرگتر است")
        elif guess > secret_number:
                print("عدد کوچکتر است")
        else:
            print(f"افرين عدد درست{secret_number}بود")
            print(f"تعداد تلاش ها:{attempts}")
            break



play_game()

  
