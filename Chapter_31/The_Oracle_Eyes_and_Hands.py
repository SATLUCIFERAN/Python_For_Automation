

import time, pygetwindow as pg, pywinctl as pw

# --- NEW: list open windows ---
def show_open_windows(limit=40):
    """Print titles of currently open desktop windows (deduped), plus the active one."""
    try:
        active = pw.getActiveWindow()
        if active and (active.title or "").strip():
            print(f"\nActive window: {active.title}")
    except Exception:
        pass

    seen, titles = set(), []
    for getter in (pg.getAllWindows, pw.getAllWindows):
        try:
            for w in getter():
                t = (w.title or "").strip()
                if t and t not in seen:
                    seen.add(t); titles.append(t)
        except Exception:
            continue

    print(f"\nOpen windows ({len(titles)}):")
    for i, t in enumerate(titles[:limit], 1):
        print(f" {i:2d}. {t}")
    if len(titles) > limit:
        print(f" ...and {len(titles)-limit} more.")
    print()  # spacing

def find_title(alternatives, timeout=6, poll=0.2):
    alts = [tuple(s.lower() for s in a) for a in alternatives]
    end  = time.time() + timeout
    while time.time() < end:
        for get in (pg.getAllWindows, pw.getAllWindows):
            for w in get():
                t = (w.title or ""); tl = t.lower()
                if any(all(n in tl for n in needles) for needles in alts):
                    return t
        time.sleep(poll)

def move_resize(title, x, y, w, h):
    for win in pw.getWindowsWithTitle(title) + pg.getWindowsWithTitle(title):
        try:
            if getattr(win, "isMinimized", False) or getattr(win, "isMaximized", False):
                win.restore()
            # nudge twice; some apps ignore the first try
            for _ in range(2):
                win.moveTo(int(x), int(y)); time.sleep(.05)
                win.resizeTo(int(w), int(h)); time.sleep(.05)
            win.activate(); time.sleep(.1)
            return True
        except:
            pass
    return False

def tile():
    # Show what's open so you can tune the title needles
    show_open_windows()

    # STRICT match for the Google window you actually want.
    left  = find_title([
        ("google - google chrome",),        # Google home page
        # Add another precise option if you use it, e.g.:
        # ("google gemini - google chrome",),
    ])

    right = find_title([
        ("q4_report",), ("foxit",), ("q4","pdf"), (".pdf - foxit pdf reader",)
    ])

    if not left or not right:
        print("Couldn't find both windows. Make sure Google/Gemini is its own window (drag tab out) "
              "and the PDF is in Foxit/Acrobat. See the list above to copy exact titles.")
        # Print again in case titles changed during matching
        show_open_windows()
        return

    sw, sh = pw.getScreenSize()  # fine for single-monitor

    # Tile
    move_resize(left,  0,      0, sw//2, sh)     # left
    move_resize(right, sw//2,  0, sw//2, sh)     # right
    move_resize(left,  0,      0, sw//2, sh)     # activate LEFT last so it’s in front

if __name__ == "__main__":
    tile()




