
cipher = """
af p xpkcaqvnpk pfg, af ipqe qpri, gauuikifc tpw, ceiri udvk tiki afgarxifrphni cd eao-
-wvmd popkwn, hiqpvri du ear jvaql vfgikrcpfgafm du cei xkafqaxnir du xrwqedearcdkw pfg
du ear aopmafpcasi xkdhafmr afcd fit pkipr. ac tpr qdoudkcafm cd lfdt cepc au pfwceafm
epxxifig cd ringdf eaorinu hiudki cei opceiopcaqr du cei uaing qdvng hi qdoxnicinw tdklig dvc-
-pfg edt rndtnw ac xkdqiigig, pfg edt odvfcpafdvr cei dhrcpqnir--ceiki tdvng pc niprc kiopaf dfi
mddg oafg cepc tdvng qdfcafvi cei kiripkqe
"""

mapping = {
    'a': 'i', 'f': 'n', 'p': 'a', 'x': 'p',
    'k': 'r', 'c': 't', 'q': 'c', 'v': 'u',
    'n': 'l', 'i': 'e', 'e': 'h', 'r': 's',
    'g': 'd', 'u': 'f', 't': 'w', 'w': 'y',
    'd': 'o', 'o': 'm', 'm': 'g', 'h': 'b',
    'j': 'q', 'l': 'k', 's': 'v', 'b': 'b'
}

decrypted = ''.join(mapping.get(char, char) for char in cipher)

print("Decrypted message:")
print(decrypted)

