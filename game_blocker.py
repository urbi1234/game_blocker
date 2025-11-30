from pynput.keyboard import Listener
import threading
import time
import os
tipke=[]

def write_to_file(key):
    letter = str(key)
    letter = letter.replace("'", "")

    tipke.append(letter)
    print(tipke)
    
    
def poglej_tipke():
    stevec=0
    stevec+=tipke.count("w")
    stevec+=tipke.count("a")
    stevec+=tipke.count("s")
    stevec+=tipke.count("d")
    tipke.clear()
    if stevec>20:
        shutdown_pc()

def shutdown_pc():
    os.system("shutdown /s /t 0")
    print("Shutdown")

    
    
# Collecting events until stopped
def skener():
    with Listener(on_press=write_to_file) as l:
        l.join()

threading.Thread(target=skener).start()

while True:
    time.sleep(30)
    poglej_tipke()
