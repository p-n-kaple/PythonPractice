list1 = [1,2,3]
list2 = list1.copy() # shallow copy

list2. append (4)

print(list1,id(list1))
print(list2,id(list2))

#PracticeProblem 1
1
2

class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
       n = len(nums)
       ans =[]
       ans.append(nums[0])
       for i in range (1,n):
         ans.append(ans[i-1]+nums[i])
       return ans