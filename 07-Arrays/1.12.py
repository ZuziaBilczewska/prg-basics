categories = ["Food", "Transport", "Rent", "Entertainment"]
expenses = [500, 150, 1000, 200]

most_expensive_index = expenses.index(max(expenses))
print(categories[most_expensive_index])
