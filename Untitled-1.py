import random


sim = "qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM;',./:?*&^%$#№@!~1234567890-=+|"
qw = input('Напишите нужную длинну пароля:')
parol = ""
for i in range(int(qw)):
    parol += random.choice(sim)
print(parol)

    

