class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        max_value = -1
        for i in range(len(arr) - 1, -1, -1): #loop backward
            arr[i], max_value = max_value, max(max_value, arr[i])
            #first: arr[5]= -1, max_value = 2 (old value of arr[5] before upadted)
            #second: arr[4] = 2, max_value = 2 (still 2 because 1<2)
            #...
            #fourth: arr[2] = 3, max_value = 5
        return arr