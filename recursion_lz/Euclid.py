def euclid(a: int, b: int) -> int:
    if b == 0:
        return a
    return euclid(b, a % b)

def main():
    a=int(input('Введите 1 число: '))
    b=int(input('Введите 2 число: '))
    print(f'НОД чисел {a} и {b} = {euclid(a,b)}')

if __name__ == "__main__":
    main()