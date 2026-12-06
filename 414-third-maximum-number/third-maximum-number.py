class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        temp=[]
        if len(set(nums))<3:
            return max(nums)
        else:
            for i in set(nums): 
                heapq.heappush(temp,i)
                if len(temp)>3:
                    heapq.heappop(temp)
        return temp[0]
        