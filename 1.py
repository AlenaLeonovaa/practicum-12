numbers = [int(input()) for num in range(10)]
new_list = [numbers[i-1]+numbers[i+1] for i in range(1, 9)]
print(new_list)
