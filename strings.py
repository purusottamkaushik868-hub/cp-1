# # strings.py

# A = input()  # Example input: aeiOUz

# # Step 1: Concatenate with itself
# A = A + A

# A = ''.join([ch for ch in A if not ch.isupper()])

# # Step 3: Replace vowels with '#'
# vowels = 'aeiou'
# A = ''.join(['#' if ch in vowels else ch for ch in A])

# # print(A)


   #print all subarray of given array
def printSubarry (A, start, end):
   for i in range (start, end+ 1):
      print (A[i], end = " ")
   print()

def printAllSubarray (A):
   N = len(A)
   for i in range(N):
      for j in range(i,N):
         printSubarry (A,i,j)

A= [1, 2, 3]

printAllSubarray (A)


