money_capital = 20000  # Подушка безопасности
salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
increase = 0.05  # Ежемесячный рост цен


months = 0

while True:
    if spend <= money_capital + salary:
        money_capital = money_capital + salary - spend
        months += 1
        spend = spend * 1.05
    else:
        break

print("Количество месяцев, которое можно протянуть без долгов:", months)
