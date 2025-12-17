# def count_even_odd(lst):
#     even = 0
#     odd = 0
#     for num in lst:
#         if num % 2 == 0:
#             even += 1
#         else:
#             odd += 1
#     return even, odd
# nums = [1, 2, 3, 4, 5, 6]
# print(count_even_odd(nums))  




# def remove_duplicates(lst):
#     result = []
#     for item in lst:
#         if item not in result:
#             result.append(item)
#     return result
# nums = [1, 2, 2, 3, 4, 4, 5]
# print(remove_duplicates(nums))  



# def merge_lists(list1, list2):
#     return list1 + list2
# a = [1, 2, 3]
# b = [4, 5, 6]
# print(merge_lists(a, b))  



def search_element(l, key):
    for i in range(len(l)):
        if l[i] == key:
            return i       
nums = [10, 20, 30, 40]
print(search_element(nums, 30)) 
print(search_element(nums, 10))  
