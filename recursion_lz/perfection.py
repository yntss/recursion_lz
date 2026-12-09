def perfection(num, div=1, summ=0 ):
    if num<=1: #1 и 0 несовершённые, возвращаем False
        return False
    if num==div: #Проверили все делители до нашего числа (num)
        return summ==num #Сравниваем сумму делителей с самим числом (True-число совершённое, False-несовершённое)
    if num%div==0: #Если div делитель num, то добавим его в сумму
        summ+=div
    return perfection(num,div+1,summ) #Рекурсия для прогона дальше


def main():
    num=int(input('Введите число: '))
    if perfection(num)==False:
        print(f'Число {num} - несовершённое ')
    else:
        print(f'Число {num} - совершённое')

if __name__ == "__main__":
    main()