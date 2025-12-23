class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        my_dict = {}
        status = []
        max_num = 0

        for num in nums:
            if num not in my_dict.keys():
                my_dict[num] = 1
            else: 
                my_dict[num] = my_dict[num] + 1
        
        sorted_dict = dict(sorted(my_dict.items(), key = lambda item : item[1] , reverse = True))

        my_list = list(sorted_dict.items())

        for i in range(0,k):
            status.append(my_list[i][0])

        return status
