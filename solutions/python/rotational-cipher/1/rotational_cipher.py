def rotate(text, key):
    alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    alphaupper = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    ciphertext = ''
    for index, letter in enumerate(text, start =1):
        if letter.isalpha():
            if letter.isupper():
                place = alphaupper.index(letter)
                ciphertext += alphaupper[(place + key) % 26 ]
            else:
                place = alphabet.index(letter)
                ciphertext += alphabet[(place + key) % 26]
        else:
            ciphertext += letter
    return str(ciphertext)
    pass
