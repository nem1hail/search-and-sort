
"""

    There are some lists so each file can take any.
    Separate file for the lists was made to easily edit them.

"""

from random import randint, shuffle

# Lists for the linear search algorithm. I'll use the plants list because i want. Why not. You can change if needed
people = ['Alice', 'James', 'Maria', 'Oliver', 'Sofia', 'Noah', 'Emma', 'Liam', 'Grace', 'Ethan', 'Mia', 'Lucas', 'Zoe', 'Daniel', 'Ava', 'Henry', 'Lily', 'Jack', 'Nina', 'Oscar']
plants = ['apple', 'banana', 'carrot', 'spinach', 'orange', 'potato', 'grape', 'broccoli', 'pear', 'tomato', 'mango', 'onion', 'peach', 'cucumber', 'cherry', 'pepper', 'lemon', 'pumpkin', 'plum', 'lettuce']
animals = ['dog', 'cat', 'elephant', 'tiger', 'rabbit', 'dolphin', 'eagle', 'giraffe', 'fox', 'penguin', 'turtle', 'horse', 'koala', 'wolf', 'parrot', 'zebra', 'otter', 'bear', 'kangaroo', 'owl']

# Comment if you don't want lists to be shuffled every time
shuffle(people)
shuffle(plants)
shuffle(animals)


# List for the gnome sort algorithm
numbers = []
while len(numbers) < 50:
    num = randint(0, 50)
    if not num in numbers:
        numbers.append(num)

# print(numbers)
# print(len(numbers))
# print(people)

