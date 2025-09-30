list_of_numbers = [4, 80, 85, 59, 37, 25, 5, 64, 66, 81, 20, 64, 41, 22, 76, 76, 55, 96, 2, 68]

# Your code here
sorted_list=[]
even_list=[]
def sort_odd_even(integers):
    for i in range(len(list_of_numbers)):
        if list_of_numbers[i] %2==1:
            sorted_list.append(list_of_numbers[i])
        elif list_of_numbers[i]%2==0:
            even_list.append(list_of_numbers[i])
    sorted_list.extend(even_list)
    return sorted_list

print(sort_odd_even(list_of_numbers))

