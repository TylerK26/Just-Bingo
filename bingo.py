"""Simple bingo number generator"""
import random

def bingo() -> None:
    """All the bingo logic, it's really easy to do this"""
    try:
        nums = {i for i in range(1, 76)}
        used: list[int] = []
        while True:
            value = input("Press enter for new call (Press 'x' and enter to restart)")
            if value == 'x':
                used = []
                continue
            random_num = 0
            while random_num == 0 or random_num in used:
                random_num = random.choice(tuple(nums))
            if random_num in used:
                continue
            if 0 <= random_num <= 15:
                print('B' + str(random_num))
            elif 16 <= random_num <= 30:
                print('I' + str(random_num))
            elif 31 <= random_num <= 45:
                print('N' + str(random_num))
            elif 46 <= random_num <= 60:
                print('G' + str(random_num))
            elif 61 <= random_num <= 75:
                print('O' + str(random_num))
            used.append(random_num)
    except KeyboardInterrupt:
        return

def main() -> None:
    """Main method for running bingo"""
    bingo()

if __name__ == '__main__':
    main()
