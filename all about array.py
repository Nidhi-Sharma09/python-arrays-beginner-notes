from array import *
#caretion of array and taverse means loop through it like visting them
my_array= array('i', [1,2,3,4,5,6,7,8])
for i in my_array:
    print(i)
##output: line wise we will get 1 2 3 4 5 6 7 8 



#ascessing element through index
print(my_array[0])
##output: we will get 1 which is at index 0



#append an element to our array using append method ()
my_array.append(9)
print(my_array)
##output: we will get the element 9 inserted in our list of array



#inserting value at a particular index
my_array[0]=11
print(my_array)
##output: at index 0 we will get 11



#extend our array by using a new array
my_array1= array('i', [12,13,14,15,16,17])
my_array.extend(my_array1)
print(my_array)
##output: this will combaine our first array with the 2nd one



#add element in list by using fromlist()
templist= [18,19,20]
my_array.fromlist(templist)
print(my_array)
##output: it will add 18,19,20 at the end of our list means my_array



#removing an element
my_array.remove(11)
##output: it will remove 11 only when 1st time it occusrs



#remove the last element using pop function
my_array.pop()
##output: it will remove the last most element



#fetch any element through index using index
my_array[10]
##output: it will return aynthing or any element existing at the 10th index



#buffer_info() tells about the address ou the element our array
print(my_array.buffer_info())
##output: (2199907519712, 16) the fisrt part is the address and the 2nd part is total no. of element in the array



#if i want to find how many times one element is repeting or how many time the element is in the list of arry we will use count()
my_array.count(8)
##output: it will show many times 8 is repeating in the areray



#contert array to bytes by using tobytes() method     
# note: priviously tostring() was used but with upgrade it became outdated and now we use tobytes()
str_array=my_array.tobytes()
print(str_array)
##output: it will coonvert our array in bytes expression like \x00\x00\x00\x08\x00\x00\x00\t



#convert array to list
print(my_array.tolist())
##output: it will simply showcase our array in form of a list