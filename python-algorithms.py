# TASK 1 - Create a variable that is the sum of two numbers
x = 3
y = 4
sum=x+y
print(sum)

 
# TASK 2 - Create an array and then create a new variable that is equal to the last element in the array
bag = ["candy", "phone", "food"]
Chicken={
    "candy": "spicy",
    "phone": "broken",
    "food": {"bubblegum":"Pink",
             "Seeds":"apple"
}}
print(bag [2])

 
# TASK 3 - Create a conditional statement that will print "success" to the console with a truthy statement, and it will also log "error" with a falsely statement
pizza="junkfood"
if pizza:"junkfood", print("success")
else:print("error")

    
# TASK 4 - Create a loop that will log to the console exactly 4 times
#loop that runs 4 times
corndog= "i love food"
for corndog in range (4):
    print("i love food")
 
"""
TASK 5 - Create a function called max that returns the biggest number in a given array

Examples:
 
max([1,27,1,5])
 
Output: 27
 
max([-9000, 237891, 2779, 0, 32.7, 9])
 
Output: 237891
"""
arr=[1,2,3,4,5,6]
print(max(arr))
max=arr[5]
#if number in arr is max, max=answer
#(number>max): max=number
print("start max:", arr[0])
for number in arr:
    #for numbers in the array
    print("checking:", number)
    #display Checking:#
    if (number>max):
        #if the number is > than the current max, 
        print("NEW MAX:", number)
        #it'll become the new max. 
        max=number

print("NEW MAX:", number)

"""
TASK 6 - Create a function called sum that returns the sum of numbers from a given array
 
Examples:
 
sum([1,2,3,4]);
 
Output: 10
 
sum([32.7, -45.5, 0, 31])
 
Output: 18.2
"""
eggrolls=[1,2,3,4,5]
#this is the list
sum=0
#the starting number is 1. 
for i in eggrolls:
    #the integer in eggroll is:
    sum=sum+i
    #answer=sum(which is zero) + the integers in the list.
    print("sum of eggrolls is: ", sum)
    #print sum of eggrolls is: answer here

"""
TASK 7 - Create a function called reverseString that reverses a string and returns the reversed string
 
Examples:
 
reverseString("Hello world")
 
Output: "dlrow olleH"
 
reverseString("My name is Collin")
 
Output: "nilloC si eman yM"
"""
color= 'labubu'
#the word color equals to labubu
reverse_string=color[::-1]
#that is the function telling color to reverse itself
#the [::-1] is needed at the end
print(reverse_string)
#this is the print formula to display the reverse string
"""
TASK 8 - Create a function called reverseArray that reverses the order of elements in an array and returns it
 
Examples:

reverseArray([1,2,3,4,5])
 
Output: [5,4,3,2,1]
 
reverseArray(["Hello", "my", 5, true])
 
Output: [true, 5, "my", "Hello"]
"""
example=[1,2,3,4,5,6,7,8,9]
reverse_string=example[::-1]
print(reverse_string)
#aint it the same as task number 8??? Im a bit confused
 
"""
TASK 9 - Create a function called sortNumbers that orders an array of
integers, floating point, or negative numbers from smallest to greatest and returns the array
 
Examples:
 
sortNumbers([5,7,2,8])
 
Output: [2,5,7,8]
 
sortNumbers([-3, 4.5, 2.1, -67, 987])
 
Output: [-67, -3, 2.1, 4.5, 987]
"""
abc=[-4,-55,678,34,10,1000]
abc.sort #this is the function
print("ascending order:",abc)# this is how you write it for displaying print

abc.sort(reverse=True)
print("Descending order:", abc)
#this is the descending order function/forula
"""
TASK 10 - Create a function called firstOccurrence that searches for a specific number and it's
first occurrence in an array, if the number is found, return
the index that the number is at. if it is not found, return "Number not found". The function
should have two parameters: an array and a number to search for
 
Examples:
 
firstOccurrence([1,3,7,2, -4], 7)
 
Output: "First occurrence of 7 was found at index 2"
 
firstOccurrence([-3, 3, 3, 6, 1], 3)
 
Output: "First occurrence of 3 was found at index 1"
 
firstOccurrence([3.7, -2, 6, 90, 1], 798)
 
Output: "798 was not found"
"""
#nah im good. Too lazy to use brain power.