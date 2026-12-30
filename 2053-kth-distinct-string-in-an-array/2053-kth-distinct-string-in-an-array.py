class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:

        result = []
        for i in range(len(arr)):
            if  arr.count(arr[i]) == 1:
                result.append(arr[i])
            else:
                continue
        if len(result)<k:
            return ""
        else:
            return result[k-1]

        