def summarize_prompt(text):
    return f"Summarize the following text line by line in JSON FORMAT:{text} "


def translate_prompt(text,language):
    return f"Translate the following text into {language} text IN JSON FORMAT:{text} "


def rewrite_prompt(text,tone):
    return f"Rewrite the following text in {tone} tone IN JSON FORMAT:{text} "