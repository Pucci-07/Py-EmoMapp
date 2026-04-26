#!/usr/bin/env python3

from dico import dico

def decode_simple(strings) :
    decoded_strings= []
    decoded_strings.clear()
    for i in strings :
        if i in dico :
            decoded_strings.append(dico[i])
        else :
            print(f"l'émojis {i} n'est pas dans la wordlist  que nous possédons ")
    print(f"le cipher en claire est  : {"".join(decoded_strings)}")
def decode_salt(strings_encode) :
    decoded_strings = []
    decoded_strings.clear()
    salt = []
    for index,emo in enumerate(strings_encode) :
        if (index %2) != 0 :
            decoded_strings.append(dico[emo])
        else :
            salt.append(emo)
    print(f"le cipher  en claire est : {"".join(decoded_strings) } ")
    print(f"le salt était{"".join(salt)}")






