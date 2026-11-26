'''-----------------------------------------------------------------------

Problem Title: Find a string
Problem Link: /challenges/find-a-string
Author: Horrid-12
Language: python3

-----------------------------------------------------------------------'''



def count_substring(string, sub_string):
    count = 0

    for i in range(len(string) - len(sub_string) + 1):
        if string[i:i + len(sub_string)] == sub_string:
            count += 1

    return count

