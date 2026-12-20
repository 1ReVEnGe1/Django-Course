numbers  = [60, 2, 3, 4, 50, 6, 7, 20 , -2]


def cal_max(numbers):
    max = numbers[0]
    
    for num in numbers:
        if num > max:
            max = num
        
    return max    

def cal_min(numbers):
    min = numbers[0]
    
    for num in numbers:
        if num < min:
            min = num
            
    return min

def cal_sum(numbers):
    sum = 0
    
    for num in numbers:
        sum += num    
            
    return sum
    
    
print('Max', cal_max(numbers))
print('Min', cal_min(numbers))
print('Sum', cal_sum(numbers))