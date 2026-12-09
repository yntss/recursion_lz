def perfection(num, div=1, sum=0 ):
    if num<=1:
        return False
    if num==div:
        return sum==div
    if num%div==0:
        sum+=div
    return perfection(num,div+1,sum)


def main():
    num=int(input('Введите число: '))
    if perfection(num)==False:
        print(f'Число {num} - несовершённое ')
    else:
        print(f'Число {num} - совершённое')

if __name__ == "__main__":
    main()