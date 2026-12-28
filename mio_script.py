# -*- coding: utf-8 -*-
"""
Created on Mon May 18 10:25:01 2026

@author: Utente
"""

import sys

def main():
    # sys.argv[0] è il nome dello script
    # sys.argv[1:] sono gli argomenti passati
    if len(sys.argv) < 2:
        print("Uso: ./mio_script.py <arg1> <arg2> ...")
        sys.exit(1)  # Esce con codice di errore

    print("Nome script:", sys.argv[0])
    print("Argomenti ricevuti:")
    for i, arg in enumerate(sys.argv[1:], start=1):
        print(f"  {i}: {arg}")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Errore: {e}")
        sys.exit(1)