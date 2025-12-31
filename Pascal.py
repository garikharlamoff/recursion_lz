def pascal_triangle(n):
    #Выход из функции
    if n==1:
        return [[1], [1,1]]
    else:
        #Создание рядов
        end = pascal_triangle(n-1)
        a = end[-1]
        b = [1]
        for i in range(1, len(a)):
            b.append(a[i-1] + a[i]) #Сложение элементов
        b.append(1)
        return end + [b]

def main():
    st = int(input('Количество строк: '))-1
    tri = pascal_triangle(st)
    print('________________\n')
    for st in tri:
        print(st)

if __name__ =='__main__':
    main()