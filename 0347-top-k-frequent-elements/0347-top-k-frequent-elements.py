class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        books = {

        }
        
        result = []
        result_1 = []
        result_2 = []


        for i in nums:
            books[i] = books.get(i,0)+1
      
        for num,freq in books.items():
         result.append((num,freq))
        arr = sorted(result, key=lambda x: x[1], reverse=True)
        for i in range(1,k+1):
           result_1.append(arr.pop(0))
        for i in result_1:
           result_2.append(i[0])
       
                


        
        
        return result_2
        