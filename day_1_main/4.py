numbs=[8,1,2,2,3]
baru=[]

for i in range(len(numbs)):
    kecil=0
    for j in range(len(numbs)):
        if numbs[i]>numbs[j]:
            kecil+=1
    baru.append(kecil)
print(baru)