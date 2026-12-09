def permutations(lst):
    if len(lst)<=1: #В списке 0 или 1 элемент
        return [lst]
    result=[]
    for i in range(len(lst)): #Перебираем каждый элемент списка
        current=lst[i] #Текущий
        remaining=lst[:i] + lst[i+1:] #Оставшиеся без текущего
        for p in permutations(remaining): #permutations(remaining) список всех перестановок для оставшихся элементов
            result.append([current] + p) #Берём текущий элемент (current), и к нему добавляем каждую перестановку из оставшихся элементов p, добавляем в result
    return result 

def main():
    lst=input('Введите список, через пробел :').split() #Подсмотрено в интернете: задаём список через инпут, разделяя пробелом
    print(f'Все перестановки списка {lst}')
    print(permutations(lst))

if __name__ == "__main__":
    main()