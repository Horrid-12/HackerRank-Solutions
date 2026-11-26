'''-----------------------------------------------------------------------

Problem Title: Mutations
Problem Link: /challenges/python-mutations
Author: Horrid-12
Language: python3

-----------------------------------------------------------------------'''


def mutate_string(string, position, character):
    return string[:position] + character + string[position + 1:]


