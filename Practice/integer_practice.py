def pin_extractor(poem):
    secret_code = ''
    lines = poem.split('\n')
    for line in lines:
        if line.strip():
            secret_code += line[0]
    return secret_code

poem = """Stars and the moon
shine in the sky
white and bright
until the end of the night"""

print(pin_extractor(poem))