class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        st=set()
        ind=res=0
        for i in s:
            while i in st:
                st.remove(s[ind]    )
                ind+=1
            st.add(i)
            res=max(res,len(st))
        return res

        