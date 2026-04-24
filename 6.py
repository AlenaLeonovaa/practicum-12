number = int(input())
divisors = []

for num in range(1, int(number ** 0.5) + 1):
    if number % num == 0:
        divisors.append(num)
        if num != number // num:
          divisors.append(n // i)

divisors.sort()
print(divisors)
