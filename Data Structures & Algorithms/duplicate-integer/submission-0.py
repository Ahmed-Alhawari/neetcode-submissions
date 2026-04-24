class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        dictionary = set()

        for num in nums:
            if num in dictionary:
                return True
            dictionary.add(num)
    
        return False
                 
         