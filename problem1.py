data = [[10, 20], [40], [30, 56, 25], [10, 20], [33], [40]]

result = []
for i in data:
    if i not in result:
        result.append(i)

print(result)
