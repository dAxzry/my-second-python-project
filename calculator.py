a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))

result1 = a+b
result2 = a-b
result3 = a*b


print(f"Сумма: {result1}")
print(f"Вычитание: {result2}")
print(f"Умножение: {result3}")


if b == 0: 

    
    print("На 0 делить нельзя!")
    print("Нельзя получить остаток от деления!")
    


else: 

    result4 = a/b
    result5 = a%b
    result6 = a**b
    

    print(f"Деление: {result4}")
    print(f"Остаток от деления: {result5}")
    print(f"Возведение в степень: {result6}")

    