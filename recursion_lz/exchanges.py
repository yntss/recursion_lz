list=[1,2,3]
def permutations(list):
    if len(list)<=1:
        return [list]
    result=[]
    for i in range(len(list)):
        current=list[i]
        remaining=list[:i] + list[i+1:]
        for p in permutations(remaining):
            result.append([current] + p)
    return result

def main():
    list=input('Введите список, через пробел :').split()
    print(f'Все перестановки списка {list}')
    print(permutations(list))

if __name__ == "__main__":
    main()