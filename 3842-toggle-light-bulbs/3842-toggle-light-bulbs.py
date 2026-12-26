class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        books = {

        }
        result = []

        for i in bulbs:
          books[i] = books.get(i,0)+1
        for k,i in books.items():
            if i % 2 == 0:
                continue
            else:
                result.append(k)
        return sorted(result) 

        