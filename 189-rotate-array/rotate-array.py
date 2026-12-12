class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        if k>len(nums):
            k=k%len(nums)
        temp=nums[:len(nums)-k]
        print("temp",temp)
        nums[:]=nums[len(nums)-k:]
        print("nums",nums)
        for i in temp:
            nums.append(i)

        return nums