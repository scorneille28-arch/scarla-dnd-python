import random
import time

from draw import draw_d20, draw_d6, draw_d4

def print_dramatic_text(text: str, delay=0.1):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

if __name__ == '__main__':
    # create character by collecting user input (name + class)
    # print character sheet
    # specify roll that must be beat and enemy initiative by collecting user input
    # any buffs / debuffs?
    # any critical success / failure?

    name = input('Name: ')
    role = input('Role: ')

    print('Your name is ' + name + ' and your role is ' + role + '.')
    print_dramatic_text('Our adventure begins a small little cottage on a west side ...')
    print_dramatic_text('You are know as a one of the best flower makers on the west side and the king as heard about your work. He likes it so much that he wants you to do the flower arrganments for his daughters weeding ...')

    lives = 8

    input('Press Enter to roll a d6.')
    roll = random.randint(1, 6)
    draw_d6(roll)

    if roll == 1 or roll == 2:
        print_dramatic_text('ouch! you lost 2 lives!')
        lives -= 2
    elif roll == 3 or roll == 4:
        print('you survived ... but lost 1 life.')
        lives -= 1
    else:
        print('immaculate! you lost 0 lives!')

    print(f'you have {lives} lives left!')

