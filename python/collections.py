cart = ["apple", "banana", "orange"]
print(cart)
cart.append("donuts")
cart.append("milk")
cart.append("eggs")
print(cart)

cart.remove("banana")
cart.pop(1) #cart.pop() removes the last item if there is no index
print(cart)

cart.append("bananas")
cart.append("bananas")
print(cart)

cart.sort()
print(cart)

#slicing
fruit = cart[0:3]
print(fruit)

count = cart.count("bananas")
print(count)

squares = []
for i in range(1, 10):
    squares.append(i*i)
print(squares)

#list comprehension 
squares = [x*x for x in range(1, 10)] #same as above loop 

cart_b = [item for item in cart if item.startswith("b")]
print(cart_b)

inventory = [0] * 10 # list of size 10 with all values 0
inventory[4] = 100 
print(inventory)

# set
book_genres = {"romance"}
book_genres.add("sci-fi")
book_genres.add("mystery")
print(book_genres)
aset = set() # empty set

lst = [1,1,2,2,3,3,4,4,5,5]
unique = set(lst) # unique values from lst
print(unique)

# dictionary
fav_snacks = {"Andrea": "Chocolate", "David": "Chips", "Cecilia": "Fruit"}

david = fav_snacks["David"]
print(david)

for key in fav_snacks:
    print(fav_snacks[key])

for key, value in fav_snacks.items():
    print(key, value)

if "Rita" in fav_snacks:
    print(fav_snacks["Rita"])
else: 
    fav_snacks["Rita"] = "Ice Cream"