import os

sentence = (
    "Sorry, I saw your wave in my mirror, but the 7:42 was already "
    "two minutes behind, my doorway was wedged with schoolbags, and "
    "braking for you would have parked me inside the bakery van "
    "breathing on my rear bumper."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(sentence + "\n")
print(sentence)
