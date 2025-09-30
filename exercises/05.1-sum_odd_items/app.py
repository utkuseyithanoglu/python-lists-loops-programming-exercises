my_list = [4,5,734,43,45,100,4,56,23,67,23,58,45]

def sum_odds():
    total=0
    for i in my_list:
        if i%2==1:
            total=total+i
    return total
print(sum_odds)



# Your code here
