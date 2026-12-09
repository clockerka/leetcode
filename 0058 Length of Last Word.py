def length_of_last_word(s):
    s = s.rstrip(" ")
    probel = s.rfind(" ")
    dlina = len(s)
    return dlina - probel - 1
