# A.-Line-Trip
t = int(input())
for _ in range(t):
	n, x = map(int, input().split())
	lst = list(map(int, input().split()))
	_max = lst[0]
	for i in range(len(lst)-1):
		tot = abs(lst[i] - lst[i + 1])
		if tot > _max:
			_max = tot
	_max1 = (x - max(lst)) * 2
	print(max(_max, _max1))
