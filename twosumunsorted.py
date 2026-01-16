def solve(question,target):
    all={}
    for i,num in enumerate(question):
        value=target-num
        if value in all:
            return [all[value],i]
        all[num]=i
    return []
        



question=[1,2,6,3,9,4]
print(solve(question,9))