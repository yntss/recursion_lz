def convert_to_base(a: int,b: int):
    digits = '0123456789ABCDEF'  
    if a==0:
        return "0"
    if a < b:
        return digits[a]
    return convert_to_base(a//b, b) + digits[a % b]

def main():
    a=int(input('Введите число: '))
    b=int(input('Введите систему счисления (от 2 до 16): '))
    print(f'Число {a}, в {b}-ичной системе счисления: {convert_to_base(a,b)}')

if __name__ == "__main__":
    main()
    