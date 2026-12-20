
"""

    Gnome sort is very hard to understand.
    I couldn't write the comment but i'll do for sure after demo
    doge left now :(

"""

from lists import numbers

def main(items):
    i = 1
    while i < len(items):
        if i == 0 or items[i - 1] <= items[i]:
            i += 1
        else:
            items[i - 1], items[i] = items[i], items[i - 1]
            i -= 1
    return items

