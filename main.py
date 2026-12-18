import random

with open("strings", "r", encoding="utf-8") as file:
    lines = [line.strip() for line in file if line.strip()]

print("нажми Enter для новой фразы (или напиши 'exit'): ")

while True:
    user_input = input()
    if user_input.lower() == "exit":
        break
    print(random.choice(lines))
