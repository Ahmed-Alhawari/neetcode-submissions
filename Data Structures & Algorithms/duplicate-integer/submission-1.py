class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        dictionary = set()

        for num in nums:
            if num in dictionary:
                return True
            else:
                dictionary.add(num)
    
        return False
                 
         