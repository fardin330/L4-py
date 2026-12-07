# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 06:51:17 2026

@author: fardin
"""
'''
taklif0
'''

adad=float(input("adad ra begir:"))
if adad >=0:
    print("mosbat ast")
else:
    print("manfi ast")
#mosbat ast




number=float(input("adad ra begir:"))

if number%2==0:
    print("zoj")

else:
    print(" fard")

#zoj

'''
taklif1
'''

batry=float(input("darsad batry ro begir:"))

if batry<20:
    print("sharjer ra vasl konid")

print("baresy tamam shod")
#baresy tamam shod
'''
taklif2
'''

product=float(input("mojody mahsol:"))

if product>0:
    print("amkan kharyd vojod darad")

else:
    print('mahsol namojod ast')
#amkan kharyd vojod darad
'''
taklif3
'''

kharyd=float(input(" mablagh kharyd:"))

if kharyd>1000000:
    print("rayagan")
elif kharyd>500000:
    print('30hezar')
else:
    print("60 hezar")
#60 hezar
'''
taklif4
'''

password=input("ranz obor ra begir")

if len(password)>8:
    if not password.isdigit():
        if ' ' not in password:
            print("ramz ghabole")
        else:
            print("ramz eshtebah ast")
    else:
        print("ramz faghat adad ast")     
else:
    print(" ramz kotah ast")



password=input("ramz obor ra begir:")

if len(password)<8:
    print("ramz kotah ast")

if password.isdigit():
    print("ramz faghat adad ast")

if ' ' in password:
    print("ramz fasele darad")


'''
taklif6
'''
number_one=float(input(" adad aval:"))
number_two=float(input("adad dovom:"))
amaliat=input('amalyat ryazay:')

if number_one+number_two:
    print(amaliat)
    
if   number_one*number_two:
    print(amaliat)
 
if  number_one/number_two:
    print(amaliat)

if  number_one-number_two:
    print(amaliat)




























'''
taklif5
'''
username=input("name karbar:")
password=input("ramz ra begirid:")

users=["ali","mahdi","farhad"]
passmord_moshtarak= "python123"

if username in number:
    if password==passmord_moshtarak:
        print("khosh amadid")
   
    else:
        print("ramz eshtebah ast")
   
else:
    print("karbar peyda nashod")
      
    
    
    
    
    
   
    



































