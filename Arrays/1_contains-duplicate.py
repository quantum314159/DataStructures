# LeetCode Q. 217 Given an integer array nums, 
# return true if any value appears at least twice in the array, 
# and return false if every element is distinct.

# LeetCode Q. 287  Find the Duplicate Number
# Given an array of integers nums containing n + 1 integers where 
# each integer is in the range [1, n] inclusive.
# There is only one repeated number in nums, return this repeated number.
# You must solve the problem without modifying the array nums and using only constant extra space.


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:

        seen = set()

        for i in nums:
            if i in seen:
                return True
            seen.add(i)
        return false