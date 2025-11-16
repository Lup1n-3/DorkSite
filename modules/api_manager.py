from .config import load_config, save_config

def add_api():
    cfg = load_config()
    api = input("Ingresa nueva Google API Key: ").strip()
    cse = input("Ingresa nuevo Google CSE-ID: ").strip()

    if not api or not cse:
        print("API y CSE-ID no pueden estar vacíos.")
        return

    cfg.setdefault("Google-API", [])
    cfg.setdefault("Google-CSE-ID", [])

    cfg["Google-API"].append(api)
    cfg["Google-CSE-ID"].append(cse)

    save_config(cfg)
    print("API Key y CSE-ID agregados correctamente.")

def list_apis():
    cfg = load_config()
    apis = cfg.get("Google-API", [])
    cse_ids = cfg.get("Google-CSE-ID", [])

    if not apis or not cse_ids:
        print("No hay APIs configuradas aún.")
        return

    print("\nAPIs configuradas:\n")
    for i, (a, c) in enumerate(zip(apis, cse_ids), start=1):
        print(f"{i}) API: {a} | CSE-ID: {c}")

def remove_api():
    cfg = load_config()
    apis = cfg.get("Google-API", [])
    cse_ids = cfg.get("Google-CSE-ID", [])

    if not apis or not cse_ids:
        print("No hay APIs configuradas para eliminar.")
        return

    list_apis()
    try:
        idx = int(input("\nNúmero de API a eliminar: ").strip())
    except ValueError:
        print("Entrada inválida.")
        return

    if idx < 1 or idx > len(apis):
        print("Índice fuera de rango.")
        return

    api_removed = apis.pop(idx - 1)
    cse_removed = cse_ids.pop(idx - 1)
    cfg["Google-API"] = apis
    cfg["Google-CSE-ID"] = cse_ids
    save_config(cfg)
    print(f"Eliminados: API={api_removed}, CSE-ID={cse_removed}")
