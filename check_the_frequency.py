test_dict = {'Codingal'  : 2,   'Sinchan'  :   2 ,  'Five'  :  2, 'for'  : 3 ,  'Coding'  : 1}

print("The original dictionary : "  + str(test_dict))

K = 2 

res = 0

for key in test_dict:
    if test_dict[key] == K:
        res = res + 1

print("Frequency of K is :" + str(res))