import random 
a='It is certain'
b='It is decidedly so'
c='Without a  doubt'
d='Yes – definitely'
e='You may rely on it'
f='As I see  it, yes'
g='Most likely'
h='Outlook good'
i='Yes Signs point to  yes'
j='Reply hazy'
k='try again'
l='Ask again later'
m='Better not tell you now'
n='Cannot predict now'
o='Concentrate and ask  again'
p='Dont count on it'
q='My reply is no'
r='My sources say  no'
s='Outlook not so good'
t='Very doubtful'
answers = [a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t] 
print('Hello Stupid!, I am the Magic 8 Ball, Wtf is your  name?')
stoopid = input() 
print('Hello ' + stoopid) 
def Magic8Ball(): 
    print('Ask me a lame question...') 
    input() 
    print (answers[random.randint(0, len(answers)-1)] )
    Replay() 
  
def Replay(): 
    print ('Do you have another questions')
    reply = input() 
    if reply == 'Y'or'y'or'yes'or'Yes'or'YES': 
        Magic8Ball()
    elif reply == 'N'or'n'or'NO'or'no'or'No': 
        exit() 
    else: 
        print('DumBitch!!','you stoopid!!') 
        Replay() 
Magic8Ball()