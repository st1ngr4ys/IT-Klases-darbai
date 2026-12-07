with open("C:/Users/DESKTOP/Documents/mokykla/IT/Duomenys.txt","r")as f:
    kl_sk= int(f.readline()) # gaunamas klausimu skaicius
    eil = []
    for i in range(kl_sk):
        eil.append(f.readline().split())
    # print(eil)
    didziausias = 0
    for i in range(kl_sk): #iesko 
        for j in range(3,len(eil[i]),2):

            if  didziausias < float(eil[i][j]):
                didziausias = float(eil[i][j])

    # print(didziausias)
    sunkus_kl=[]
    for klausimas in eil: #iesko sunkiu klausimu (klausimai kurie uztruko 9,8 s atsakyti)
        for i in range(3,len(klausimas),2):
            if float(klausimas[i]) == didziausias:
                sunkus_kl.append(klausimas[0])
    
    # print(sunkus_kl)

    komandu_sar = []
    for i in range(kl_sk): #sukurs sarasa tik su kamandu pavadinimais
            for j in range(2,len(eil[i]),2):
                if eil[i][j] in komandu_sar:
                    False
                else:    
                    komandu_sar.append(eil[i][j])

    # print(komandu_sar)
    statistika = []
    for komanda in komandu_sar:
        suma = 0
        kiekis = 0
        for i in range(len(eil)):
            for j in range(len(eil[i])):
                if komanda == eil[i][j]:
                    kiekis +=1
                    suma = suma + float(eil[i][j+1])
        statistika.append((komanda, kiekis, suma))

    print(kl_sk, '\n' ,sunkus_kl, '\n',statistika)