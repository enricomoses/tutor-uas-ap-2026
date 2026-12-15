nums = [8,1,2,2,3]
hasil = []

for i in range(len(nums)):
    count = 0

    for j in range(len(nums)):
        if nums[j] < nums[i]:
            count += 1

    hasil.append(count)

print(hasil)