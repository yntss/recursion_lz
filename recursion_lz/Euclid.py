def euclid(a: int, b: int) -> int:
    if b == 0: #По свойству НОДА, если б = 0, то НОД равень модуль а
        return abs(a)
    return euclid(b, a % b) #Обычный алгоритм Евклида

def main():
    a=int(input('Введите 1 число: '))
    b=int(input('Введите 2 число: '))
    print(f'НОД чисел {a} и {b} = {euclid(a,b)}')

if __name__ == "__main__":
    main()