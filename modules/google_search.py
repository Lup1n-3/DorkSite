import os
import random
from googleapiclient.discovery import build

from .config import load_config
from .history import is_dork_done, mark_dork_done
from .sql_scanner import scan_urls_with_sqlmap

def _get_random_api():
    cfg = load_config()
    apis = cfg.get("Google-API", [])
    cse_ids = cfg.get("Google-CSE-ID", [])
    if not apis or not cse_ids:
        raise RuntimeError("No hay APIs configuradas. Usa el menú para agregar al menos una.")
    if len(apis) != len(cse_ids):
        raise RuntimeError("google_dorker.yaml está corrupto: tamaño de listas distinto.")
    idx = random.randrange(len(apis))
    return apis[idx], cse_ids[idx]

def google_search(query, max_results=50):
    api_key, cse_id = _get_random_api()
    service = build("customsearch", "v1", developerKey=api_key)

    results_per_page = 10
    start_index = 1
    urls = []

    while start_index <= max_results:
        try:
            res = service.cse().list(
                q=query,
                cx=cse_id,
                num=results_per_page,
                start=start_index
            ).execute()
        except Exception as e:
            print(f"[ERROR] Error llamando a la API de Google: {e}")
            break

        items = res.get("items", [])
        if not items:
            break

        for item in items:
            link = item.get("link")
            if link and link not in urls:
                urls.append(link)

        start_index += results_per_page

    return urls

def scan_single_dork(dork):
    dork = dork.strip()
    if not dork:
        print("Dork vacío.")
        return

    if is_dork_done(dork):
        print("[INFO] Este dork ya fue analizado anteriormente (historial).")
        cont = input("¿Quieres re-analizarlo? (s/N): ").strip().lower()
        if cont != "s":
            return

    print(f"\n[INFO] Buscando URLs para dork: {dork}\n")
    google_query = dork
    urls = google_search(google_query, max_results=50)

    if not urls:
        print("[INFO] No se encontraron URLs para este dork.")
        mark_dork_done(dork)
        return

    print(f"[INFO] Se encontraron {len(urls)} URLs. Iniciando escaneo SQLi...\n")
    scan_urls_with_sqlmap(urls, dork, max_workers=10)
    mark_dork_done(dork)

def scan_dork_file(path):
    path = os.path.expanduser(path)
    if not os.path.isfile(path):
        print(f"[ERROR] No se encontró el archivo: {path}")
        return

    with open(path, "r") as f:
        dorks = [l.strip() for l in f if l.strip()]

    if not dorks:
        print("[INFO] El archivo no contiene dorks válidos.")
        return

    print(f"[INFO] Dorks cargados: {len(dorks)}\n")

    for d in dorks:
        if is_dork_done(d):
            print(f"[SKIP] Dork ya analizado (historial): {d}")
            continue
        scan_single_dork(d)
