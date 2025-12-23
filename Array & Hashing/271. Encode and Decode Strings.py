class Solution:
  def encode(self, strs: List[str]) -> str:
    my_string = ""
    for i in range(len(strs)):
      my_string = my_string + "+" + strs[i]
    print(my_string)
    
  def decode(self, str: str) -> List[str]:
    my_list = str.split("+")
    print(my_list)
    
my_solution = Solution()
print(my_solution.encode(["hello", "how", "are", "you"]))
print(my_solution.decode("hello+how+are+you"))