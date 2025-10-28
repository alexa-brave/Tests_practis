def capitalize(text):
    if text == "":
        return ""
    first_char = text[0].upper()
    rest_substring = text[1:]
    return f"{rest_substring}{first_char}"