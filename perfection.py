def is_perfect_number(a,k,t):
    #Выход из функции
    if k==1:
        return False
    elif a==1:
        return k==t
    else:
        #Проверка числа
        for i in range(2,int(a / 2) + 1): 
            if a % i==0:
                t+=i
        return is_perfect_number(1,k,t)

def main():
     a=int(input('Число для проверки: '))
     k=a
     t=1
     print('__________________\nЧисло совершенное: ',is_perfect_number(a,k,t))

if __name__ =='__main__':
    main()