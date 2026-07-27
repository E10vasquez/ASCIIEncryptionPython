nonenc = input("please input your message you would like to encrypt!")
nonelist = list(nonenc.replace(' ', ''))
#print(nonelist)
#nonelist = list(nonenc)

encmesnum = []
encmeslist = []
encmes = ""
#print(nonelist)

#Changed ASCII
for i in nonelist:
    #print(ord(i))
    let = ord(i) - 5
    encmesnum.append(let)
    
#Encrypted Message
for i in encmesnum:
    #print(i)
    enclet = chr(i)
    encmeslist.append(enclet)
    
#print(encmeslist)

encmes = encmes.join(encmeslist)

print(f"You're encrypted message is: {encmes}")

decmes = input("What message would you like to decrypt?")





#Below are additional test comments I added



#print(encmesnum)

#print(nonenc)

#encpro = (ord(nonenc)-5)

#print(encpro)

#encmessage = chr(encpro)

#print(encmessage)

