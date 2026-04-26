#!/usr/bin/env python
import time
import sys

def print_lyrics(text, delay=0.1):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush() # Force l'affichage du caractère
        time.sleep(delay)  # Pause entre chaque lettre
    print() # Saut de ligne à la fin

