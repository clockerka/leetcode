def length_of_last_word(s):
    news = s.rstrip(" ")
    probel = news.rfind(" ")
    dlina = len(s)
    return dlina - probel - 1
