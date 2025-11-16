import os
from .config import DATA_DIR

DORK_HISTORY = os.path.join(DATA_DIR, "dork_history.log")
URL_HISTORY = os.path.join(DATA_DIR, "url_history.log")

def _ensure_files():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.isfile(DORK_HISTORY):
        open(DORK_HISTORY, "a").close()
    if not os.path.isfile(URL_HISTORY):
        open(URL_HISTORY, "a").close()

def _read_set(path):
    _ensure_files()
    with open(path, "r") as f:
        return set(l.strip() for l in f if l.strip())

def _append_line(path, line):
    _ensure_files()
    with open(path, "a") as f:
        f.write(line.strip() + "\n")

def is_dork_done(dork):
    return dork.strip() in _read_set(DORK_HISTORY)

def mark_dork_done(dork):
    _append_line(DORK_HISTORY, dork)

def is_url_done(url):
    return url.strip() in _read_set(URL_HISTORY)

def mark_url_done(url):
    _append_line(URL_HISTORY, url)

def show_dork_history():
    _ensure_files()
    with open(DORK_HISTORY, "r") as f:
        lines = [l.strip() for l in f if l.strip()]
    if not lines:
        print("No hay dorks en el historial aún.")
        return
    print("\nHistorial de dorks analizados:\n")
    for d in lines:
        print(f"- {d}")
