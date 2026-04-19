L = [4,5,1,2,9,7,10,8]
print("Original List :", L)

#variable to store the sum of the list 
count = 0 

#finding the sum 
for i in L:
    count +=1

#divide the total elements by 
#numbe of element 
average = count/len(L)

print("sum = ", count)
print("average = ", average)

#Sorting the elements of the list 
L.sort()

#printing the first element
print("Smallest element is :", L[0])

#print the last element
print("Largest element is : ", L[-1])
