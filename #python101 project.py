#python101 project
number_book= {'leen':'1111111111'
              ,'khalid':'2222222222'
              ,'mahmod':'3333333333'
              , 'hessah':'4444444444'
              }

name = (input('enter a number'))
if name == number_book['leen']:
    print('this is leen')
elif name == number_book['hessah']:
    print('hessah')
elif name==number_book['khalid']:
    print('khalid')
elif name== number_book['mahmod']:
    print('mahmod')
elif name == str(name):
    print('invalid')
# try doing it using the index
elif name < 999999999:
    print('invalid')
elif name >10000000001:
    print('invalid')
elif name != number_book :
    print('not found')


def addnewnuber ():
    newnumber = 1
    for i in range (newnumber):
     key = input('enter the name')
     value= int(input('enter the number'))
    while value > 10000000001:
             (value) =int(input('try again'))
             
    while value <999999999:
             value=int(input("try again"))
    
    number_book[key]=value


addnewnuber()


print(number_book)