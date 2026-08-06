'''
how to play this game:
you input a number
then the code  will ask you some questions
then he will guess the number
'''
low=0
high =10000
medium =(high+low)//2
flag =True
num=int(input('Please input a number between 10000 and 0 \n'))
while flag :
    print('is your number '+str(medium))
    a=input('if your number is equal to  '+str(medium)+'  then press e  \n'+'if your number is less than  '+str(medium)+'  then press l \n'+ 'if your number is more than ' +str(medium) + '  then press m \n' )
    if(a=='e'):
        print('game over \n  you lost \n hahahahahahahahah  \n loser')
        flag=not flag
    elif(a=='l'):
        high = medium
        medium =(low+high)//2
    elif(a=='m'):
        low = medium 
        medium = (low+high)//2
    else:
        print('invalid input e or l or m')