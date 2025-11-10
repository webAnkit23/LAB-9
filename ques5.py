def find_max_min(*nums):
    if not nums : 
        return None, None
    
    min = max = nums[0]

    for n in nums : 
        if n < min : 
            min = n
        if n > max :
            max = n
    
    return [min, max]


a,b = find_max_min(10,11,12,-2,45,561)

print(a,b)