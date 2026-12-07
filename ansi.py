def put(*args):
    print(*args,end='')

def altscreen(enter):
    if enter:
        put("\033[?1049h")
    else:
        put("\033[?1049l")

def up(n):
    put("\033["+str(n)+"A")

def down(n):
    put("\033["+str(n)+"B")

def goto(y,x):
    return '\033['+str(y)+';'+str(x)+'H'

def clear():
    put('\033[2J\033[H')

def clearln():
    put('\033[2K\r')

def home():
    put('\r')

def bgBlack():return '\033[40m'
def bgRed():return '\033[41m'
def bgGreen():return '\033[42m'
def bgYellow():return '\033[43m'
def bgBlue():return '\033[44m'
def bgMagenta():return '\033[45m'
def bgCyan():return '\033[46m'
def bgWhite():return '\033[47m'
def bgGray():return '\033[100m'
def reset():return '\033[0m'
