# Write a function html(template) that takes a t-string and returns a str in which every interpolated value is HTML-escaped, while the literal text you wrote is kept unchanged. This exercise needs Python 3.14 or later.

import html as html_module

def html(template):
    result = ""

    for part in template:
        result += part
        if part is not template[-1]:
            pass

    return result
