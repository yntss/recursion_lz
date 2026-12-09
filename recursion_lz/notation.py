def permutations(*list):
    if len(list)<=1:
        return print(f'{list}')
    result=[]
    for i in range(len(list)):
        current=[]
    remaining = items[:i] + items[i + 1:]
    for p in permutations(remaining):
        result.append(current)



a=int(input('число'))
b=int(input('делитель'))
def euclid(a: int, b: int) -> int:
    if b == 0:
        return a
    return euclid(b, a % b)
euclid(a,b)






a=int(input('Введите число'))
b=int(input('Введите систему счисления (от 2 до 16)'))
def convert_to_base(a: int,b: int):
    digits = '0123456789ABCDEF'  
    if a==0:
        return "0"
    if a < b:
        return digits[a]
    return convert_to_base(a//b, b) + digits[a % b]
convert_to_base(a,b)
    