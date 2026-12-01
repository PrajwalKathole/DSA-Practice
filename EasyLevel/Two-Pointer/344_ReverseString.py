s = ["h","e","l","l","o"]
left = 0
right = len(s)-1 
while left < right:
    s[left],s[right]=s[right],s[left]
    left +=1 
    right-=1 
print(s)



ya madhe apn right element means last element la first element means left element sobt swap kela ahe 
O(N) time madhe anne O(1) space madhe 