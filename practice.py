#123456789
#987654321

#  WriteaprogramtoinputTstrings(S)fromuserandprintcountofvowelsandconsonantsinit.
#  Input:
#  2
#  List
#  Apple
#  Output:
#  13
#  23 
 
        # if we know how many subarray of each element is coming we can solve this problem faster, how many subarrays index 3 is present??
        # S=[3,-2,4,-1,2,6] 
 
# T=int(input())
# for _ in range(T):
#     S=input.strip()
#     vowvels=0
#     consonants=0
# for ch in S:
    
# if S.islower() in "aeiou":
#     vowvels+=1
# else:
#     consonants+=1
# print(f{vowvels})

# def SubArrayGoodorNot(arr):
#     finalsum = 0
#     for i in range(len(arr)):
#         for j in range(i, len(arr)):
#             output = []
#             for k in range(i, j + 1):
#                 output.append(arr[k])
#             intsum = sum(output)
#             finalsum = intsum
#     return finalsum

# arr = list(map(int, input().split()))
# print(SubArrayGoodorNot(arr))




def count_subarrays_including_index(arr, index):
    """
    Returns the number of subarrays that include the element at a given index.
    Formula: (index + 1) * (len(arr) - index)
    """
    n = len(arr)
    return (index + 1) * (n - index)


def list_subarrays_including_index(arr, index):
    """
    Lists all subarrays that include the element at the given index.
    """
    n = len(arr)
    subarrays = []
    for start in range(0, index + 1):
        for end in range(index, n):
            subarrays.append(arr[start:end + 1])
    return subarrays


# Example usage:
S = [3, -2, 4, -1, 2, 6]
i = 3  # element index (0-based)

count = count_subarrays_including_index(S, i)
print(f"Element at index {i} = {S[i]}")
print(f"Number of subarrays including index {i}: {count}")

# Optional: show all subarrays that include index i
print("\nSubarrays including index 3:")
for subarray in list_subarrays_including_index(S, i):
    print(subarray)


def(subarrayofsSum(arr):
    n len(arr)
    






    






