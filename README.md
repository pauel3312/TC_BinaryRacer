Utility for ease of BINARY RACER and HEX RACER Levels of the game Turing Complete


# HOW TO USE:
1st off, there is a variable near the top of main.py called HEX.
You should set it to true if you want to beat hex racer, and false if you're on binary racer.
Then, you can launch the script. You then have a 2 second delay to bring your Turing Complete window into view.
This allows the script to pick up the locations of the number 1 and 2 on your screen. 
It uses the distance between them to extrapolate the positions of the others.

when you launch the main.py, it will ask you if you want it to be fully auto (answer should be 0 or 1).
In fully auto mode, it uses OCR and a few rules I have implemented in the script to find the text on the screen and enter it in binary.
In auto mode, the 'is' from 'What is' and the 'in' from 'in binary?' should be visible on either side of the number, as the script uses these words to find the boundaries of the number.
It is still a good thing, however, to make the text as big as possible while fitting these constraints.
Full auto mode is reliable enough on binary, but I could not get it to the end of level 7 on hex. This is why there is semi manual mode.

In Semi manual mode, you will enter the digits manually, essentially doing the work of the OCR tool.
The script has several steps in that: when you enter the number, it clics the digits, then clicks 'submit', then has a return-home mechanism.
By default, this Return-home mechanism is to click at the position where the mouse was after the first number was validated.
This works for me because I have two displays (if you can overlay your terminal on top of the game with powertoys always on top or something like that, this can work aswell).
However, there is an untested, commented out line of code near the end of the script that should make it alt-tab. 
You can try and use it to make your terminal window go back to focus once it has entered the number.

## NB:

The screenshots are specific to my machine, and sometimes dont work, on different zoom levels, for example.
If it is not working right away with errors such as `pyautogui.ImageNotFoundException`, replace the screenshots in ./images with images you will have taken of the same things.
you need:
- 1.png : image of the least significant bit switch (with 1 on it)
- 2.png : image of the second to least significant bit switch (with 2 on it)
- submit.png : image of the "submit" button.

The last 2 are used only for auto mode, and they are:

- start.png : image of the 'start' button in binary racer
- start_hex.png : image of the 'start' button in hex racer

