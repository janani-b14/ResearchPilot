
import re


def clean_text(text):

    # Remove excessive spaces
    text = re.sub(r'[ \t]+', ' ', text)

    # Remove excessive blank lines
    text = re.sub(r'\n{3,}', '\n\n', text)

    # Remove unnecessary spaces at the beginning
    # and end of the text
    text = text.strip()

    return text
