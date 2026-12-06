class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        nums.sort()
        mina=nums[0]
        maxa=nums[len(nums)-1]
        for i in nums:
            if i!=mina and i!=maxa:
                return i
        else:
            return -1
        