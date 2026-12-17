class Solution(object):
    def countSeniors(self, details):
        """
        :type details: List[str]
        :rtype: int
        """
        count =0
        for i in details:
            age = int(i[11:13]) 
            """int()coverts string into int"""

            if age >60:
                count+=1
        return count        
