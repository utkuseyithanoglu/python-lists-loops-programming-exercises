all_names = ["Romario", "Boby", "Roosevelt", "Emiliy", "Michael", "Greta", "Patricia", "Danzalee"]

def zsy(z):
    a=[]
    if z[0]=="R":
        a.append(z)
    return a

resulting_names=list(filter(zsy,all_names))
# Your code here

print(resulting_names)




