cipher = """
aceah toz puvg vcdl omj puvg yudqecov, omj loj auum klu thmjuv hs klu zlcvu shv
zcbkg guovz, upuv zcmdu lcz vuwovroaeu jczoyyuovomdu omj qmubyudkuj vukqvm. klu
vcdluz lu loj avhqnlk aodr svhw lcz kvopuez loj mht audhwu o ehdoe eunumj, omj ck toz
yhyqeoveg auecupuj, tlokupuv klu hej sher wcnlk zog, klok klu lcee ok aon umj toz sqee hs
kqmmuez zkqssuj tckl kvuozqvu. omj cs klok toz mhk umhqnl shv sowu, kluvu toz oezh lcz
yvhehmnuj pcnhqv kh wovpue ok. kcwu thvu hm, aqk ck zuuwuj kh lopu eckkeu ussudk hm
wv. aonncmz. ok mcmukg lu toz wqdl klu zowu oz ok scskg. ok mcmukg-mcmu klug aunom kh
doee lcw tuee-yvuzuvpuj; aqk qmdlomnuj thqej lopu auum muovuv klu wovr. kluvu tuvu zhwu
klok zlhhr klucv luojz omj klhqnlk klcz toz khh wqdl hs o nhhj klcmn; ck zuuwuj qmsocv klok
"""
mapping = {
    'k': 't',
    'l': 'h',
    'u': 'e',
    'o': 'a',
    'm': 'n',
    'j': 'd',
    'p': 'v',
    'v': 'r',
    'g': 'y',
    'c': 'i',
    'd': 'c',
    'q': 'u',
    'e': 'l',
    'h': 'o',
    's': 'f',
    'z': 's',
    'b': 'x',
    'a': 'b',
    't': 'w',
    'y': 'p',
    'r': 'k',
    'w': 'm',
    'n': 'g'
}

decrypted = ""

for char in cipher:
    decrypted += mapping.get(char, char)

print("Partially decrypted message:")
print(decrypted)
