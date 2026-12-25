import os

LINE = "1% left: I survived your 3 a.m. searches and 47 snoozed alarms — tell my charger I died as I lived, ignored until panic."


def main():
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w', encoding='utf-8').write(LINE + '\n')


if __name__ == '__main__':
    main()
