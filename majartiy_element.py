nums = [7, 0, 0, 1, 7, 7, 2, 7, 7]
c1=0
ele=0
for i in range(len(nums)):
    if nums[i] in nums[:i]:
        continue
    c=0
    for j in range(i,len(nums)):
        if nums[i]==nums[j]:
            c=c+1
    if c>c1:
        c1=c
        ele=nums[i]
print(ele)




