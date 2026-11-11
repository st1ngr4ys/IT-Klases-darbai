with open("slaptazodziai.txt", "r") as f: #pasizymeti ka daro kaip atidaro faila
    slap_list = f.read().split() #["vfv"vf","fff"]
    kiekis = len(slap_list)

    print(slap_list)
#1. Parašykite funkciją ivertink(slaptazodis),
# kuri grąžina taškus 0–5: ilgis ≥ 10, yra didžioji raidė, mažoji raidė, skaitmuo, specialus simbolis. 
#2. Atmeskite slaptažodžius iš „draudžiamų“ sąrašo (123456, qwerty, slaptazodis…).
#3. Išrūšiuokite failo slaptažodžius į „silpnas / vidutinis / stiprus“.

    #1

    def ivertinimas(slapt):
        sk = False
        ilgis = False
        d = False
        m = False
        char = False
        # score = 0
        if len(slapt) >= 10:
            ilgis = True
            # score += 1

        for i in slapt:
            if i.isdigit():
                sk = True 
                # score += 1

        for i in slapt:
            if not i.isalnum() and not i.isalpha():
                char = True
                # score += 1

        for i in slapt:
            if i.isupper():
                d = True
                # score += 1

        for i in slapt:
            if i.islower():
                m = True
                # score += 1

        # final = (5*score)//(len(slapt))
        # return final
        return [sk, ilgis, d, m, char]

    def taskai(iver):
        tas = 0
        for i in iver:
            if i == True:
                tas += 1
        return tas

    for i in range(kiekis):
        print("Ivertinta nuo 1 iki 5:", taskai(ivertinimas(slap_list[i])))

    #2

    def draudziami(slapt): 
        draudziami = ["123456", "qwerty", "12345678","abc"]
        for i in slapt:
            for j in draudziami:
                if i == j:
                    slapt.remove(i)
    
        return slap_list

    print("Naujas sarašas, be draudžiamų slaptažodžių: ", draudziami(slap_list))

    #3 

    def isrusiuoti(slapt):
        silpni = []
        vidutinis = []
        stiprus = []
        for i in slap_list:
            if taskai(ivertinimas(i)) < 3:
                silpni.append(i)
            elif taskai(ivertinimas(i)) == 3:
                vidutinis.append(i)
            elif taskai(ivertinimas(i)) == 4:
                vidutinis.append(i)
            else:
                stiprus.append(i)
        return silpni, vidutinis, stiprus

    print("Sarašai silpnų, vidutiniu ir stiprių slaptažodžių",isrusiuoti(slap_list)) 
