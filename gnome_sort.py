
"""

    Gnome sort is very hard to understand.
    Короче говоря, у нас есть каретка, сравнивающая два числа в ряду.
    Каретка ставится на 1 позицию (сравнение 0 и 1) и сравнивает:
    Если число слева меньше числа справа - всё остается, каретка идет дальше.
    Если число справа больше числа слева - каретка меняет их и идет назад.
    Так повторяется до тех пор, пока каретка не дойдет до конца. Тогда список отсортирован!
    🥳🥳🥳🎇🎇🎇🎊🎊🎊🪅🪅🪅🙌🙌🙌🎉🎉🎉
    Imagine this was English

"""

from lists import numbers
import decorators


def main(items):
    i = 1
    while i < len(items):
        if i == 0 or items[i - 1] <= items[i]:
            i += 1
        else:
            items[i - 1], items[i] = items[i], items[i - 1]
            i -= 1
    return items


def demo(items):
    print(items)
    i = 1
    while i < len(items):
        print(f'\ni = {i}. Comparing {items[i]} and {items[i - 1]}')
        if i == 0 or items[i - 1] <= items[i]:
            print(f'Elem {items[i - 1]} > elem {items[i]}. Going forward...')
            i += 1
        else:
            items[i - 1], items[i] = items[i], items[i - 1]
            print(f'Elem {items[i - 1]} < elem {items[i]}. Swap them, going back...')
            i -= 1
    return items

print(demo(numbers))
