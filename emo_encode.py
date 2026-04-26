#!/usr/bin/env python3

from dico import dico_inverse
import string
import random
char_encode=[]
char_encode.clear()

def encode_strings_simple(strings):
    for i in  strings :
        if i  in dico_inverse :
             char_encode.append(dico_inverse[i])
        else :
             print(f"le caractère {i} n'est pas dans le dico ")
    print(f"le message mapper donne : {"".join(char_encode)}")


def encode_strings_salt(strings) :
    for i in  strings :
#        rl=random.choice(string.ascii_letters)
        char_encode.append(dico_inverse[random.choice(string.ascii_letters)])
        if i in dico_inverse :
            char_encode.append(dico_inverse[i])
        else :
            print(f"le caractère {i} n'est pas dans le dico ")
    strings_encode = "".join(char_encode)
    print(f"le message mapper donne : {strings_encode}")
#    print("".join(char_encode))
