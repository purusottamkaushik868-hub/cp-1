

#que 1  s = "Py Pr"
# output = ' '.join(s.split()[::-1])
# print(output)




# que  2 s = 'Py Pr'
# result = ' '.join(word[::-1] for word in s.split())
# print(result)



#que3 
S = "ABEC"
vowels = "AEIOUaeiou"
count = 0

for i in range(len(S)):
    if S[i] in vowels:
        count += len(S) - i

print(count)
