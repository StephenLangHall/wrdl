def put(*args):
    print(*args,end='')

def goto(y,x):
    return '\033['+str(y)+';'+str(x)+'H'

def clear():
    put('\033[2J\033[H')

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
