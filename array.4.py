arr = [10, 20, 30, 40, 50]
n = int(input("Enter an increment number: "))

new_arr = [x + n for x in arr]

print("Original array:", arr)
print("Incremented array:", new_arr)
