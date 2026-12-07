from ansi import *
import random as rn
import os

width=40
buf=(width-5)//2
words=[]
with open("/home/finn/Code/wrdl/words") as f:
    words=f.readlines()

def draw(guess,word):
    up(1)
    clearln()
    put(" "*buf)

    for i,c in enumerate(guess):
        if c==word[i]:
            put(bgGreen()+c+reset())
        elif c in word:
            put(bgYellow()+c+reset())
        else:
            put(bgGray()+c+reset())

    down(1)
    home()

altscreen(True)

try: size=os.get_terminal_size()
except: pass
else: width=size.columns

wins=0
while True:
    word=rn.choice(words).strip()
    WIN=False
    clear()
    for t in range(0,6):
        while (guess:=input((" "*(buf-1))+">").lower()+"\n") not in words:
            up(1)
            clearln()
        guess=guess.strip()
    
        draw(guess,word)
    
        if guess==word:
            WIN=True
            wins+=1
            break
    
    if WIN:
        print("\n"+(" "*(buf-2))+bgGreen()+"YOU WON!!"+reset())
    else:
        print("\n"+(" "*buf)+bgBlue()+word+reset())

    if input("\n"+(" "*(buf-4))+bgGray()+"Replay? (y/N)"+reset()+" ").lower().strip() != "y":break

altscreen(False)
print(bgGreen()+str(wins)+reset())
