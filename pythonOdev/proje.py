def flatten(liste):
    sonuc = []
    for eleman in liste:
        if isinstance(eleman, list):
            sonuc.extend(flatten(eleman))
        else:
            sonuc.append(eleman)
    return sonuc

def ters_cevir(liste):
    sonuc = []
    for eleman in reversed(liste):
        if isinstance(eleman, list):
            sonuc.append(ters_cevir(eleman))
        else:
            sonuc.append(eleman)
    return sonuc

if __name__ == "__main__":
    liste1 = [[1, "a", ["cat"], 2], [[[3]]], "dog", 4, 5]
    liste2 = [[1, 2], [3, 4], [5, 6, 7]]
    print(flatten(liste1))
    print(ters_cevir(liste2))
    