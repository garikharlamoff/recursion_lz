def gcd(a,b):
    #Выход из функции
    if b == 0:
        return a
    return gcd(b,a % b) #Алгоритм Евклида

def main():
     print('__________________\nНОД: ',gcd(int(input('Первое число: ')),int(input('Второе число: '))))

if __name__ =='__main__':
    main()