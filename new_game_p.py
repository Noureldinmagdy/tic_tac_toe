shape1 =  ['','','']
shape2 =  ['','','']
shape3 =  ['','','']


def show(display1 , dispaly2 , display3):
    print(display1)
    print(dispaly2)
    print(display3)


def moves():
    where = input("please enter row and colum\n")
    if where == '11':
        shape1[0] = input("X OR O\n").upper()
    elif where == '12':
        shape1[1] = input("X OR O\n").upper()
    elif where == '13':
        shape1[2] = input("X OR O\n").upper()

        
    if where == '21':
        shape2[0] = input("X OR O\n").upper()
    elif where == '22':
        shape2[1] = input("X OR O\n").upper()
    elif where == '23':
        shape2[2] = input("X OR O\n").upper()

        
    if where == '31':
        shape3[0] = input("X OR O\n").upper()
    elif where == '32':
        shape3[1] = input("X OR O\n").upper()
    elif where == '33':
        shape3[2] = input("X OR O\n").upper()




def check():
    if (shape1[0] == shape1[1]  == shape1[2] != '' ) or (shape2[0] ==shape2[1] ==shape2[2] !='') or(shape3[0] ==  shape3[1] == shape3[2] !='') or (shape1[0] == shape2[0] == shape3[0] !='') or (shape1[1] ==  shape2[1] == shape3[1] !='') or (shape1[2] == shape2[2] == shape3[2] !='') or (shape1[0] == shape2[1] ==shape3[2] !='') or(shape1[2] == shape2[1] == shape3[0] !='') :
        print("*** you win ***")
        return True
    elif '' not in shape1 + shape2 + shape3 :
        print("tie")
        game = False
        
    else:
        return False
        
    


game = True
while game: 
    show(shape1,shape2,shape3)
    moves()
    if check():
        show(shape1,shape2,shape3)
        game = False

        
    
