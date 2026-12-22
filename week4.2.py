n = int(input("enter the range: "))
even = 0
odd = 0

for i in range(1, n + 1):
    if i % 2 == 0:
        even += 1
    else:
        odd += 1

print("even numbers count:", even)
print("odd numbers count:", odd)
