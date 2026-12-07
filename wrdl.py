from ansi import *
import random

buf=7
width=30

def draw(tries,word):
    for y,tri in enumerate(tries):
        put(" "*buf)
        for x,c in enumerate(tri):
            color=""
            if c==word[x]:
                color=bgGreen()
            elif c in word:
                color=bgYellow()
            else:
                color=bgGray()
            put(color+c+reset())
        print()

words=[]
with open("/home/finn/Code/wrdl/words") as f:
    words=f.readlines()

while True:
    tri=0
    word=random.choice(words).strip()
    tries=[
        "     ",
	    "     ",
	    "     ",
	    "     ",
	    "     ",
	    "     ",
        ]
    while True:
        put(reset())
        clear()
        draw(tries,word)
        if tri>5 or tries[tri-1]==word:
            print(goto(tri+2,buf+1)+bgBlue()+word+reset())
            break
        while (p:=input(goto(tri+1,buf+1)+bgGray()).lower())!="quit":
            if p.isalpha() and len(p)==5 and p+"\n" in words: break
        tries[tri]=p
        tri+=1
    while (commense:=input(goto(tri+4,0)+"Play again? (Y/n) ").lower()) not in ["y","n"]:pass
    if commense=="n":break
