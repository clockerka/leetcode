def length_of_last_word(s):
    s = s.rstrip(" ")
    probel = s.rfind(" ")
    dlina = len(s)
    return dlina - probel - 1
print(length_of_last_word("   fly me   to   the moon  "))