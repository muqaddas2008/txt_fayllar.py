def nusxa(manba, nishon):
    try:
        with open(manba, "r", encoding="utf-8") as f:
            qatorlar = f.readlines()

        qatorlar.reverse()

        with open(nishon, "w", encoding="utf-8") as f:
            f.writelines(qatorlar)        

        return True

    except FileNotFoundError:
        return False 

natija = nusxa("kundalik.txt", "baholar.txt")
if natija:
    print("Kochirilidi!")
else:
    print("Kochirilmadi!")    