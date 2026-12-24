# Write a function same_text(a, b) that returns True when two strings are equal after ignoring case and differences in how accented letters are stored. Test it with the German word Straße against STRASSE, and with café written with a precomposed é against the same word written as e plus a combining accent.

import unicodedata

def same_text(a, b):
    a = unicodedata.normalize("NFC", a).casefold()
    b = unicodedata.normalize("NFC", b).casefold()

    return a == b


if __name__ == "__main__":
    print(same_text("Straße", "STRASSE"))
    print(same_text("café", "cafe\u0301"))
