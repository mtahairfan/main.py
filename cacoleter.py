print (''' \t WELLCOME 
       THIS IS A CALCOLETOR 
       THAT CAN PERFORM THE 
       FOUR BASIC OPPERATIONS 
       BY \n \t muhammad taha''')


def cloco():
    a = int(input ('ENTER THE FIRST NUMBER:'))
    b = (input ('ENTER THE OPERATION :'))
    c = int(input ('ENTER THE SECOND  NUMBER:'))
    if (b == '+'):
        print (f'{a} + {c} = {a+c}')
    elif (b=='-'):
        print (f'{a}-{c} = {a-c}')
    elif(b=='*'):
        print (f'{a}*{c}={a*c}')
    elif (b=='/'):
        print (f'{a}/{c}={a/c}')
    else :
        print ('hello world')

cloco()