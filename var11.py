data = [("еда", 100),("одежда", 500),("еда", 200),("техника", 1000),("одежда", 300)]

result = {}

for category, amount in data:
    if category in result:
        result[category] += amount
    else:
        result[category] = amount
print(result)
