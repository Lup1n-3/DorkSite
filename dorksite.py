#!/usr/bin/env python3
import os
from modules.api_manager import add_api, list_apis, remove_api
from modules.google_search import scan_dork_file, scan_single_dork
from modules.history import show_dork_history

BANNER = r"""
================================================
                 DorkSite
   Massive Google Dorking + SQLi Scanner
================================================
"""

def clear():
    try:
        os.system("clear" if os.name != "nt" else "cls")
    except Exception:
        pass

def menu():
    while True:
        clear()
        print(BANNER)
        print("1) Escanear archivo de dorks")
        print("2) Ejecutar un solo dork manual")
        print("3) Agregar API Key de Google")
        print("4) Listar API Keys")
        print("5) Eliminar API Key")
        print("6) Ver historial de dorks analizados")
        print("7) Salir")
        print("")
        choice = input("Selecciona una opción: ").strip()

        if choice == "1":
            path = input("Ruta del archivo de dorks (ej: /home/usuario/Escritorio/dorks.txt): ").strip()
            if path:
                scan_dork_file(path)
            input("\n[ENTER] para volver al menú...")

        elif choice == "2":
            dork = input("Ingresa el dork: ").strip()
            if dork:
                scan_single_dork(dork)
            input("\n[ENTER] para volver al menú...")

        elif choice == "3":
            add_api()
            input("\n[ENTER] para volver al menú...")

        elif choice == "4":
            list_apis()
            input("\n[ENTER] para volver al menú...")

        elif choice == "5":
            remove_api()
            input("\n[ENTER] para volver al menú...")

        elif choice == "6":
            show_dork_history()
            input("\n[ENTER] para volver al menú...")

        elif choice == "7":
            print("Saliendo de DorkSite...")
            break

        else:
            print("Opción inválida.")
            input("\n[ENTER] para volver al menú...")


if __name__ == "__main__":
    menu()
