country_code = {'India' : '00764',
                'Russia' : '00465' ,
                'Poland' : '00342' }

print("Country code for India -")
print(country_code.get('India' , 'Not found'))

print("Country code for Japan -")
print(country_code.get('Japan', 'Not found' ))