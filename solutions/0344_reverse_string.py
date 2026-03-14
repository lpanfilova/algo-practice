def reverseString(self, s):
    """
    :type s: List[str]
    :rtype: None Do not return anything, modify s in-place instead.
    
    Approach: Two pointers.
    - Swap characters from both ends moving toward center.
    Time: O(n)
    """
    i = 0
    j = len(s) - 1
    while i < j:
        first = s[i]
        s[i] = s[j]
        s[j] = first
        i+=1
        j-=1