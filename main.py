# 1
def birlashtir_tartibla(a, b):
    return sorted(set(a + b))

royxat1 = [3, 1, 5, 2]
royxat2 = [5, 2, 8, 1]

print((royxat1, royxat2))

# 2
def ajratish(lst):
    juft = []
    toq = []

    for i in range(len(lst)):
        if i % 2 == 0:
            juft.append(lst[i])
        else:
            toq.append(lst[i])

    return juft, toq

royxat = [10, 20, 30, 40, 50, 60]
print(ajratish(royxat))


# 3
def group_elements(lst):
    if not lst:
        return []

    result = []
    current = lst[0]
    count = 1

    for i in range(1, len(lst)):
        if lst[i] == current:
            count += 1
        else:
            result.append((current, count))
            current = lst[i]
            count = 1

    result.append((current, count))
    return result


# Misol
lst = [1, 1, 2, 2, 2, 3, 1]
print(group_elements(lst))
