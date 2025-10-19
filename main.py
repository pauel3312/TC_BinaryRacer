import pyautogui as pgui
import pytesseract as ptsr
from time import sleep

HEX = True

ptsr.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
coord_submit: tuple[int, int] | None = None
coord_1: tuple[int, int]
offset: int

def find_text(text: str, data: list[str]) -> str | None:
    for line in data:
        entries = line.split('\t')
        if entries[11] == text:
            return line
    return None

def click_image(name: str):
    str = f'images/{name}.png'
    coords = pgui.locateCenterOnScreen(str, confidence=0.95)
    print(coords)
    pgui.click(coords)


def init():
    global coord_1, offset
    coord_1 = pgui.locateCenterOnScreen('images/1.png')
    print(coord_1)
    coord_2 = pgui.locateCenterOnScreen('images/2.png')
    print(coord_2)
    offset = coord_2[0] - coord_1[0]
    print(offset)

def start():
    if not HEX:
        click_image('start')
    else:
        click_image('start_hex')


miss_chars = {
    '|': '1',
    ']': '1',
    'L': '1',
    '/': '7',
    '8)': '0',
    'O': '0',
    'yA': '2', # Don't ask me why, sometimes it just did that in hex mode...
    'S': '8',
    '10)': '30'
}
def translate(string: str) -> str:
    for char in miss_chars.keys():
        string = string.replace(char, miss_chars[char])
    return string

def resolve_level():
    screen = pgui.screenshot()
    data = ptsr.image_to_data(screen)
    datalines = data.splitlines()
    txt = find_text('is', datalines)
    try:
        index = datalines.index(txt)
    except ValueError:
        txt = find_text('Whatis', datalines)
        try:
            index = datalines.index(txt)
        except ValueError:
            print(data)
            raise ValueError
    number = ''
    text = datalines[index+1].split('\t')[11]
    while text != 'in':
        quit = False
        if 'in' in text:
            q = text.index('in')
            text = text[:q]
            quit = True
        number += text
        index += 1
        text = datalines[index+1].split('\t')[11]
        print(text, end='\t')
        if quit: break
    print()
    print(number)
    number = translate(number).strip(')')
    do_number(number)


def do_number(number: str):
    number = int(number, HEX*6+10)
    print(number, bin(number))
    to_resolve = bin(number)
    for i in range(len(to_resolve)):
        if to_resolve[-i] == 'b':
            break
        if int(to_resolve[-i]):
            pgui.click((coord_1[0]+(i-1)*offset, coord_1[1]))
    global coord_submit
    if coord_submit is None:
        coord_submit = pgui.locateCenterOnScreen(f'images/submit.png', confidence=0.9)
    pgui.click(coord_submit)


if __name__ == '__main__':
    sleep(2)
    init()

    if int(input("auto? ")):
        start()
        sleep(.1)
        while True:
            resolve_level()
    n = input('number? ')
    pos = pgui.position()
    print(pos)
    while n != 'e':
        do_number(n)
        pgui.click(pos)
        #pgui.typewrite(['alt', 'tab'])
        n = input('number? ')

