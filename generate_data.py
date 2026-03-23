import random

print("Generating dataset...")

sarcastic_templates = [
    "Oh great",
    "I just love",
    "Amazing",
    "Perfect",
    "Wow",
    "Nice"
]

sarcastic_events = [
    "another assignment",
    "waiting in traffic",
    "my phone dying",
    "slow internet",
    "more work",
    "a system crash",
    "losing my data",
    "getting ignored"
]

normal_templates = [
    "I am",
    "We are",
    "They are",
    "I like",
    "This is",
    "I have"
]

normal_events = [
    "going to college",
    "working on a project",
    "eating lunch",
    "reading a book",
    "learning Python",
    "writing code",
    "watching a movie",
    "playing games"
]

with open("data_big.txt", "w", encoding="utf-8") as f:

    for _ in range(250):
        s = random.choice(sarcastic_templates) + " " + random.choice(sarcastic_events)
        f.write(s + "\t1\n")

    for _ in range(250):
        s = random.choice(normal_templates) + " " + random.choice(normal_events)
        f.write(s + "\t0\n")

print("DONE: data_big.txt created with 500 lines")