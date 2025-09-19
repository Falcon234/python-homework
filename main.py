choice = input("Так чи Ні: ")

if choice == "Так":
    print(eval(input("Введіть вираз: ")))
elif choice == "Ні":
    print("Програма завершилась")
else:
    print("Такого варіанта немає")

nme=input("ur name please")
age=input("ur age please")
years=input("скількі вам буде через - років")
ag=age+years
print(nme)
print(ag)
