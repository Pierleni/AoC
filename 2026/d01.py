dict = {}
with open("./input/d01.txt", 'r') as f:
    nums = [int(n) for n in f.read().splitlines()]
    
    for n in nums:
        if n in dict: dict[n] += 1
        else: dict[n] = 0
    
    for flag in [True, False]:  
        result = 1
        listed_dict = sorted(dict.items(), key=lambda item: item[1], reverse=flag)

        top_three = [n[0] for n in listed_dict[:3]]
        for n in top_three:
            result *= n
        print(result)