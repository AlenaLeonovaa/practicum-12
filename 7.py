numbers = list(map(int,input().split()))

even = sum([num for num in numbers if num % 2 == 0])
odd = sum([num for num in numbers if num % 2 != 0])

print (even, odd)
