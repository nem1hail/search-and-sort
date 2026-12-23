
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

@decorators.memory_measure
def main(items):
    """ Main code of the search algorithm. Yeah, THAT simple """
    found = False
    searching_item = input('Enter the value you\'re searching for: ')
    for elem in items:
        if elem == searching_item:
            found = True
            break
    if found:
        return items.index(elem)
    else:
        return -1


def demo(items):
    """ Demo if you wanna see how it works """
    found = False
    print(items)
    searching_item = input('Enter the value you\'re searching for: ')
    for elem in items:
        print(f'Element: "{elem}" with index {items.index(elem)}')
        if elem == searching_item:
            print(f'Found! {elem}\'s index: {items.index(elem)}')
            found = True
            return items.index(elem)
    if found == False:
        print(f'Couldn\'t find the "{searching_item}" in the list :(')
        return -1
        # ос.удалить(Ц:\Окна\Система32)


print(main(plants))
