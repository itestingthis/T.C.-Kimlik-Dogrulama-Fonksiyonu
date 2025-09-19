# TCKN doğrulama fonksiyonu -py3lxx2

def tckn_dogrula(tc):
    if len(tc) != 11 or not tc.isdigit():
        return False

    rakamlar = [int(d) for d in tc]

    if rakamlar[0] == 0:
        return False
    
    onuncu = ((rakamlar[0]+rakamlar[2]+rakamlar[4]+rakamlar[6]+rakamlar[8])*7 - 
              (rakamlar[1]+rakamlar[3]+rakamlar[5]+rakamlar[7])) % 10
    if rakamlar[9] != onuncu:
        return False

    onbirinci = sum(rakamlar[:10]) % 10
    if rakamlar[10] != onbirinci:
        return False

    return True

tc_input = input("TCKN gir: ").strip()
if tckn_dogrula(tc_input):
    print(" gecerli")
else:
    print("gecersiz")
