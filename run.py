import sys

import time
import importlib
import subprocess
import keyboard
import random
import os
import sys

#DEFs

def output(txt):
    print(txt)

def module(n):
    globals()[n] = importlib.import_module(n)

def wait(t):
    time.sleep(t)

def calc(p):
   return(eval(p))

def cmd(c,window):
    if window == False:
        subprocess.run(c)
    else:
        subprocess.Popen(c)
def var(n,c):
    globals()[n] = c

def rem(n,c):
    globals()[n].remove(c)

def is_pressed(k):
    return keyboard.is_pressed(k)

def wait_key(k):
    keyboard.wait(k)

def wait_for(s):
    while not s == True:
        time.sleep(0.01)

def ask(t,p=''):
    if t == 'str':
        return input(p)
    elif t == 'num':
        return int(input(p))
    elif t == 'float_num':
        return float(input(p))

def rand(a,b):
    return random.randint(a,b)

def add(list,elm):
    globals()[list].append(elm)

def get_elem(list, index):
    globals()[list][index]

def rem_index(list,index):
    del globals()[list][index]

def repeat(c,code):
    for _ in range(c):
        exec(code)

def check(c,code):
    if c == True:
        exec(code)

def scrclean():
    os.system('cls' if os.name == 'nt' else 'clear')

def close(msg=''):
    if not msg == '':
        subprocess.run(f'msg * {msg}')
    sys.exit()
def write_file(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(str(text))

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

with open(sys.argv[0], encoding="utf-8") as f:
    lines = f.read().splitlines()

for i in lines:
    exec(i)