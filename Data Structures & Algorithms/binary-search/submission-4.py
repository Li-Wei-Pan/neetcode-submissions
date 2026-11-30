class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i, j = 0, len(nums)-1
        

        while i <= j:
            pivot = i + (j - i)//2
            print(pivot)
            # when pivot == target:
            if nums[pivot] == target:
                return pivot
        
            # if pivot bigger than target
            if nums[pivot] > target:
                #change left index
                j = pivot -1
            
            if nums[pivot] < target:
                i  = pivot +1
        
        return -1

        