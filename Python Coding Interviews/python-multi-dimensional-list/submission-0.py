from typing import List


def find_max_in_each_list(nested_arr: List[List[int]]) -> List[int]:
    new_list = []
    for sublist in nested_arr: #[1,2]
        max_value = 0
        for index, ele in enumerate(sublist): #1,2
            if max_value <= ele: #1>0, 2>1
                max_value = ele #= 1--> 2
        new_list.append(max_value) #new_list[0] = 2
    return new_list
            


# do not modify below this line
print(find_max_in_each_list([[1, 2], [3, 4, 2]]))
print(find_max_in_each_list([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(find_max_in_each_list([[5, 6, 2, 8], [9], [9, 10], [11, 10, 11]]))
