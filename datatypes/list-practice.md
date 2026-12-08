# Python List Practice

[Open the Jupyter notebook](list.ipynb) to run the exercises.

Lists keep items in order, allow duplicates, and support indexing and slicing. A list is mutable and can hold values of different types.

```python
# instead of 

product1 = "laptop"
product2 = "phone"
product3 = "tab"

# stores related product or item together in a singkle colleection

gadgets = ["laptop","phone","tab"]
print(gadgets)
print(type(gadgets))
```

**Saved output**

```text
['laptop', 'phone', 'tab']
<class 'list'>
```

## Indexing and slicing

```python
stock = [100, 200, 300, 400, 500]

print(stock[0])    
print(stock[: : -1])
print(stock[0:5:3])
```

**Saved output**

```text
100
[500, 400, 300, 200, 100]
[100, 400]
```

## Mutability and shared references

```python
a = [10, 20, 30]
b = a

a[0] = 100

print(a)
print(b)
print(a == b)
print(a is b)

# same obejct is modified, so both a and b are changed. Hence, a is b is True.
```

**Saved output**

```text
[100, 20, 30]
[100, 20, 30]
True
True
```

## Adding elements to a list

### `append()`

Adds one item to the end of a list. Appending a list adds it as a nested item.

```python
products = ["Laptop", "Mouse"]
products.append("Keyboard") # here appended element is treated as a single element, so it is added at the end of the list.


products.append(["Keyboard"]) # here appended elem ent is treated as a  nested list, so it is added as a single element at the end of the list.
products.append(["Keyboard"  , "monitor"])    
print(products)
```

**Saved output**

```text
['Laptop', 'Mouse', 'Keyboard', ['Keyboard'], ['Keyboard', 'monitor']]
```

### `extend()`

Adds each item from an iterable to the end of a list.

```python
product1 = ["mumbai", "pune", "nagpur"]
product1.extend(["nashik" , "aurangabad"])  

product2 = ["mumbai", "pune", "nagpur"]
product2.extend(["ballarpur", "solapur"]) # extended fromm itrable and added at the end of the lsit .

product3 = ["mumbai", "pune", "nagpur"]
product3.extend(["america"])

product4 = ["mumbai", "pune", "nagpur"]
product4.extend("ballarsha")

print (product1)
print (product2)
print (product3)
print (product4)
```

**Saved output**

```text
['mumbai', 'pune', 'nagpur', 'nashik', 'aurangabad']
['mumbai', 'pune', 'nagpur', 'ballarpur', 'solapur']
['mumbai', 'pune', 'nagpur', 'america']
['mumbai', 'pune', 'nagpur', 'b', 'a', 'l', 'l', 'a', 'r', 's', 'h', 'a']
```

### `insert()`

Inserts an item at a specific index.

```python
products = ["Laptop", "Mouse"]
products.insert(1, "Keyboard") #

product2 = ["Laptop", "Mouse"]
product2.insert(-1, "pendrive") # here -1 is the index of last element, so it is inserted before the last element.

print(products)
print(product2) 
```

**Saved output**

```text
['Laptop', 'Keyboard', 'Mouse']
['Laptop', 'pendrive', 'Mouse']
```

### Nested lists and shared references

```python
a = [10,20]
b = [30,40]

a.append(b)

b[0] = 100

print(a)
print(b)
```

**Saved output**

```text
[10, 20, [100, 40]]
[100, 40]
```

```python
a = [10,20]
b = [30,40]

a.append(b) # a = [10, 20, [30, 40]]

b[0] = 100 

print(a)
print(b)
print(a[2] is b)
```

**Saved output**

```text
[10, 20, [100, 40]]
[100, 40]
True
```

```python
a = [10, 20]
b = [30, 40]

a.append(b.copy()) # creating copy  will point a differnet meory addredss for b and a[2] will not point to same memory address.

b[0] = 100

print(a)
print(b)
print(a[2] is b)
```

**Saved output**

```text
[10, 20, [30, 40]]
[100, 40]
False
```

## Searching, sorting, and reversing

### Searching and counting

```python
a = [10,20,30,40,50, 20]


print(a.index(30)) # returns the index of the first occurence of the element in the list.
# print(a.index(100))
# serach for an absent elemt and returns a valueerror.

print(a.count(20)) # returns the number of times the element appears in the list.
print(a.count(100)) # returns 0 as the element is not present in the list.
```

**Saved output**

```text
2
2
0
```

### `sort()` and `sorted()`

`sort()` changes the list in place. `sorted()` returns a new sorted list.

```python
a = [1,2,3,4,4,5,6,]
b = a.sort() #  modifies the orginall list and returns None

c =  [1,2,3,4,4,5,6,]
d = sorted(c) # creates a new sorted list and returns it, does not modify the original list.

print(a)
print(b)
print(d)


#for descending order = a.sort(reverse=true).
```

**Saved output**

```text
[1, 2, 3, 4, 4, 5, 6]
None
[1, 2, 3, 4, 4, 5, 6]
[1, 2, 3, 4, 4, 5, 6]
```

### Stock sorting exercise

```python
stock = [450, 120, 780, 50, 320] #list contain a quantity of stocks.

#manger wants to know the first three stocks with minimun quantiy.

print(sorted(stock)[0:3])
```

**Saved output**

```text
[50, 120, 320]
```
