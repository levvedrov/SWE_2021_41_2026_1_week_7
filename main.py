


from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
    
    for mainIndex in range(len(nums)):
        for secondaryIndex in range(mainIndex+1, len(nums)):
            if nums[mainIndex] + nums[secondaryIndex] == target: return [mainIndex, secondaryIndex]
    