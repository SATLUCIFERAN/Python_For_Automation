# pip install pywinauto
import sys, time
from subprocess import Popen
from pywinauto import Application, Desktop, keyboard

def start_notepad():
    pid = Popen(["notepad.exe"]).pid
    for be in ("uia", "win32"):
        for _ in range(12):
            try:
                app = Application(backend=be).connect(process=pid, timeout=0.5)
                win = app.top_window()
                if win and win.is_visible(): return app, win
            except: pass
            for w in Desktop(backend=be).windows(title_re=".*Notepad"):
                if w.is_visible(): return app, w
            time.sleep(0.4)
    raise RuntimeError("Notepad window not found")

def new_blank(win):
    try: win.set_focus()
    except: pass
    before = {w.handle for w in Desktop(backend="uia")\
               .windows(title_re=".*Notepad")}
    keyboard.send_keys("^n")
    t = time.time() + 5
    while time.time() < t:
        for w in Desktop(backend="uia").windows(title_re=".*Notepad"):
            if w.handle not in before and w.is_visible():
                try: w.set_focus()
                except: pass
                return w
        time.sleep(0.2)
    keyboard.send_keys("^a{DEL}")
    return win

def get_edit(win):
    for kw in ({"control_type":"Edit"}, {"control_type":"Document"}, 
               {"class_name":"Edit"}):
        try:
            ctrl = win.child_window(**kw).wrapper_object()
            try: ctrl.set_focus()
            except: pass
            return ctrl
        except: pass

def type_slow(win, txt, pause=0.12):
    try: win.set_focus()
    except: pass
    keyboard.send_keys(txt, with_spaces=True, pause=pause)

def close_no_save(win):
    try: win.set_focus()
    except: pass
    keyboard.send_keys("%{F4}")
    time.sleep(0.6)

    labels = ("Don't Save", "Don’t Save", "Don't save", "Don’t save", "No")
    for be in ("uia", "win32"):
        for dlg in (Desktop(backend=be).window(title="Notepad"),
                    Desktop(backend=be).window(class_name="#32770")):
            if not dlg.exists(timeout=0.8): continue
            for text in labels:
                try: dlg.child_window(title=text).click(); return
                except: pass
            # fuzzy button contains "dont"
            try:
                for b in dlg.descendants(control_type="Button"):
                    t = (getattr(b, "window_text", lambda:"")() or "").lower().replace("’","'")
                    if "dont" in t: b.click(); return
            except: pass
    # last resort
    try: keyboard.send_keys("{RIGHT}{ENTER}")

    except: pass

def main():
    if sys.platform != "win32": return print("Windows only")
    print("Launching Notepad...")
    _, win = start_notepad()
    win = new_blank(win)

    edit = get_edit(win)
    text = ("Dear Diary,{ENTER}"
            "I can drive apps from the inside with pywinauto!{ENTER}"
            "If I can't grab the editor, I type globally instead. Magic.")
    (edit.type_keys if edit else type_slow)(win if not edit else edit, text, pause=0.12)

    close_no_save(win)
    print("Done.")

if __name__ == "__main__":
    main()
