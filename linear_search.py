
"""

    Linear search algorithm code.
    Takes the words list from the /lists.py

    The linear search is literally the dumbest and simpliest search
    as it walks through the list element by element, finding the value,
    returning the value's index or -1 if there's no value.
    Ez pez!

"""

# Importing my custom libraries, check corresponding files to see descriprion
from lists import plants
import decorators

def main():
    """ Main code of the search algorithm. Yeah, THAT simple """
    found = False
    searching_item = input('Enter the value you\'re searching for: ')
    for elem in plants:
        if elem == searching_item:
            found = True
            break
    if found:
        return plants.index(elem)
    else:
        return -1


def demo():
    """ Demo if you wanna see how it works """
    found = False
    print(plants)
    searching_item = input('Enter the value you\'re searching for: ')
    for elem in plants:
        print(f'Element: "{elem}" with index {plants.index(elem)}')
        if elem == searching_item:
            print(f'Found! {elem}\'s index: {plants.index(elem)}')
            found = True
            return plants.index(elem)
    if found == False:
        print(f'Couldn\'t find the "{searching_item}" in the list :(')
        return -1
        # ос.удалить(Ц:\Окна\Система32)

