salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен
total = 0
expenses = spend

for month in range(10):
    total += max(0, expenses - salary)
    expenses *= 1.03

money_capital = round(total)

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", money_capital);
