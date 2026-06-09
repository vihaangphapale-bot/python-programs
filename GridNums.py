# Every Row and Colomn have same sum(15)
nums = [[0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]]

nums[2][1] = 1
x = 1
y = 2
for i in range(2, 10):
    if nums[(y+2)%3][(x+1)%3] == 0:
        nums[(y+2)%3][(x+1)%3] = i
        y = (y+2)%3
        x = (x+1)%3
    else:
        nums[(y+1)%3][x] = i
        y = (y+1)%3

for row in nums:
    print(*row)