my_list = [1, 0, 0, 0, 1, 0, 0, 0, 1, 1]

def my_function(numbers):
    new_list = []
    for i in numbers:
        if i ==1:
            new_list.append(i)
        if i==0:
            new_list.append("Yahoo")
        # The magic happens here
        
        
    return new_list
    















print(my_function(my_list))
