lst1 = list(map(int, input().split()))
lst2 = list(map(int, input().split()))
start, end = map(int, input().split())

slice_to_move = lst1[start-1:end]
slice_to_move = slice_to_move[::-1]

lst2.extend(slice_to_move)

del lst1[start-1:end]

print(lst1)
print(lst2)
