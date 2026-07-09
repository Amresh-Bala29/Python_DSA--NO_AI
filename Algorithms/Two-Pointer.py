# Two-Pointer pattern algorithms

# Converging Pointers

def isPalindrome(self, x: int) -> bool:
    num = str(x)
    if(len(num) == 1): return True
    left, right = 0, len(num) - 1
    while left < right:
        if num[left] != num[right]:
            return False
        else:
            left += 1
            right -= 1
    return True

# Parallel Pointers
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        left, right = 0, 0
        if (len(nums) == 1): pass
        while right < len(nums):
            if nums[right] != 0:
                temp = nums[left]
                nums[left] = nums[right]
                nums[right] = temp
                left += 1
                right += 1   
            else:
                right += 1

# Trigger-Based Pointers

                         