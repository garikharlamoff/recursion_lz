def convert_to_base(a,n): 
    #список значений
    val = ['0','1','2','3','4','5','6','7','8','9','A','B','C','D','E','F']
    #Выход из функции
    if a == 0:
         return ""
    return convert_to_base(a//n,n) + val[a % n] #Перевод происходит с помощью остатков

def main():
    print('__________________\nРезультат:',convert_to_base(int(input('Число: ')),int(input('Система счессления: '))))

if __name__ =='__main__': 
    main()