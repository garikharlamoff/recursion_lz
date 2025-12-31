#Импорт файлов
import notation
import Euclid
import perfection
import Pascal
#Функция выбора функции через "match case"
def main():
    ch = int(input('Функции:\n\n1 - notation\n2 - Euclid\n3 - perfection\n4 - Pascal\n\nНомер функции: '))
    match ch:
        case 1:
            notation.main()
        case 2:
            Euclid.main()
        case 3:
            perfection.main()
        case 4: 
            Pascal.main()
        case _:
            print('Функция не найдена') #Если неправильный ввод

if __name__ =='__main__':
    main()