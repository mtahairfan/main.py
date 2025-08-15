



# making a game named rock , paper , si.
print ('''INSTRUCIONS BRFOR PLAYING !!!!!!!!!!!!!
       THIS IS A CLASSIC GAME NAMED 'SNACK ; WATER ; GUN ' 
       IF YOU DONT KNOW HOW TO PLAY THIS GAME YOU CAN 
       GOOGLE IT 
       \t A GAME FROM 
       \t muhammad taha
       (IN ANY BUG PLEASE REPORT ON USERNAME@GMAIL.COM) ''')
computer = -1 
you = (input ('ENTER "s",,"w",,"g" :: '))
YOUDICT = {   
    's': 1 ,
    'w':-1,
    'g':0
}
youmun = YOUDICT[you]
if (youmun ==1  and  computer ==-1):
     print('you won')
elif (youmun == computer) :
     print('drow ')
elif (youmun==-1 and  computer==1) :
     print ('you lose ')
elif (youmun ==0 and computer ==1):
     print ('you won ')
elif (youmun ==1 and  computer ==0):
     print ('you loseee')
elif (youmun ==-1 and  computer ==0):
     print ('you won ')
elif (youmun ==0 and  computer ==-1):
     print ('you wou lose  ')
else :
     print ('sentext erorr 4044444')
     #made by taha with just 30 lines