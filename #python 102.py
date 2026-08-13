#python 102
import math
print(math.sqrt(169))
import random
print(random.randint(1,100))
import datetime
date= datetime.date (2007,3 ,3)
print(date.strftime('%A %B %Y'))
time = datetime.time(int(input('enter an hour')), 00)
print(time.strftime('%I %M %S'))
#now=datetime.datetime.today
##print(now)
alphabit = 'abcdefghijklmnopqrstuvwxyz'
print(alphabit[-6:-1])
print(alphabit[25:0:-2])
s=slice(0, 25, 2)
print(alphabit[s])
print(alphabit.index('q'))
print(len(alphabit))
text = 'i am the best player you can call'
print(text.count('a'))
print('call'in text)
print('ass'not in text)
print(text*2 )
print(text.find('a'))
print(text.rfind('a'))
print(text.find('a', 5,19))
string = 'cat, dog, human'
print(string.split(','))
lists = ['i', 'want','a','game']
newstring=' '.join(lists)
print(newstring)

print('my name is{} I am {} years old'.format(input(), input()))

ages =[12, 18, 66, 23, 21,9,17]
def adults (age):
    return age>= 18
print(list(filter(adults, ages)))
squares = [12, 9, 13, 17]
def square (num):
    return num**2
print (list(map(square, squares)))
# defult argument 
def defualt (name ='nawaf', age = 18):
    print('hey',name,'and',age,'yearsold')
defualt('khalid', 16)

#argument packing
def avg (*args):
    total= sum(args)
    numbers = len(args)
    average = total/numbers
    print(average)
avg(2,8, 9, 28)
add =bool(input('Do you want to add to your balance? (yes/NO)'))
print(add)
now = datetime.datetime.now()
year=now.strftime('%Y')
month=now.strftime('%b')
day=now.strftime('%a')
hour=now.strftime('%H')
minute=now.strftime('%M')
print('ther was a transaction today at',hour,':',minute,day,month,year )