"""

Name: Durgesh Sharma
Course: Data Science With Generative AI Course
Institute: PW Skills
"""

# 1. Create a string with your name and print it
name = "Durgesh Sharma"
print(name)

# 2. Find the length of the string "Hello World"
print(len("Hello World"))

# 3. Slice the first 3 characters from the string "Python Programming"
print("Python Programming"[:3])

# 4. Convert the string "hello" to uppercase
print("hello".upper())

# 5. Replace the word "apple" with "orange" in the string "I like apple"
print("I like apple".replace("apple", "orange"))

# 6. Create a list with numbers 1 to 5 and print it
numbers = [1, 2, 3, 4, 5]
print(numbers)

# 7. Append the number 10 to the list [1, 2, 3, 4]
lst = [1, 2, 3, 4]
lst.append(10)
print(lst)

# 8. Remove the number 3 from the list [1, 2, 3, 4, 5]
lst = [1, 2, 3, 4, 5]
lst.remove(3)
print(lst)

# 9. Access the second element in the list ['a', 'b', 'c', 'd']
lst = ['a', 'b', 'c', 'd']
print(lst[1])

# 10. Reverse the list [10, 20, 30, 40, 50]
lst = [10, 20, 30, 40, 50]
lst.reverse()
print(lst)

# 11. Create a tuple with the elements 100, 200, 300 and print it
tup = (100, 200, 300)
print(tup)

# 12. Access the second-to-last element of the tuple ('red', 'green', 'blue', 'yellow')
colors = ('red', 'green', 'blue', 'yellow')
print(colors[-2])

# 13. Find the minimum number in the tuple (10, 20, 5, 15)
nums = (10, 20, 5, 15)
print(min(nums))

# 14. Find the index of the element "cat" in the tuple ('dog', 'cat', 'rabbit')
animals = ('dog', 'cat', 'rabbit')
print(animals.index("cat"))

# 15. Create a tuple containing three different fruits and check if "kiwi" is in it
fruits = ('apple', 'banana', 'orange')
print("kiwi" in fruits)

# 16. Create a set with the elements 'a', 'b', 'c' and print it
s = {'a', 'b', 'c'}
print(s)

# 17. Clear all elements from the set {1, 2, 3, 4, 5}
s = {1, 2, 3, 4, 5}
s.clear()
print(s)

# 18. Remove the element 4 from the set {1, 2, 3, 4}
s = {1, 2, 3, 4}
s.remove(4)
print(s)

# 19. Find the union of two sets {1, 2, 3} and {3, 4, 5}
print({1, 2, 3} | {3, 4, 5})

# 20. Find the intersection of two sets {1, 2, 3} and {2, 3, 4}
print({1, 2, 3} & {2, 3, 4})

# 21. Create a dictionary with the keys "name", "age", and "city", and print it
d = {"name": "John", "age": 25, "city": "New York"}
print(d)

# 22. Add a new key-value pair "country": "USA" to the dictionary {'name': 'John', 'age': 25}
d = {'name': 'John', 'age': 25}
d['country'] = 'USA'
print(d)

# 23. Access the value associated with the key "name" in the dictionary {'name': 'Alice', 'age': 30}
d = {'name': 'Alice', 'age': 30}
print(d['name'])

# 24. Remove the key "age" from the dictionary {'name': 'Bob', 'age': 22, 'city': 'New York'}
d = {'name': 'Bob', 'age': 22, 'city': 'New York'}
d.pop('age')
print(d)

# 25. Check if the key "city" exists in the dictionary {'name': 'Alice', 'city': 'Paris'}
d = {'name': 'Alice', 'city': 'Paris'}
print('city' in d)

# 26. Create a list, a tuple, and a dictionary, and print them all
lst = [1, 2, 3]
tup = (4, 5, 6)
d = {'a': 1}
print(lst, tup, d)

# 27. Create a list of 5 random numbers between 1 and 100, sort it, and print the result
import random
lst = [random.randint(1, 100) for _ in range(5)]
lst.sort()
print(lst)

# 28. Create a list with strings and print the element at the third index
lst = ['a', 'b', 'c', 'd', 'e']
print(lst[3])

# 29. Combine two dictionaries into one and print the result
d1 = {'a': 1}
d2 = {'b': 2}
d3 = {**d1, **d2}
print(d3)

# 30. Convert a list of strings into a set
lst = ['apple', 'banana', 'apple']
print(set(lst))

print("PRACTICAL ASSIGNMENT COMPLETED")