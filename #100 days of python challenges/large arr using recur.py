def large_arr(A,n):
    if n==1:
     return A[0]
    return max(A[n-1], large_arr(A,n-1))
A=[1,10,-5,-20,3,5,7]
n=len(A)
print(f"The largest array is:{large_arr(A,n)}")
     
        
