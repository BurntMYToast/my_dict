# Create empty dictionary
my_dict = {}

# Assign values
my_dict = {1: 'apple', 2: 'ball'}
my_dict = {'name': 'John', 1: [2, 4, 3]}
my_dict = {'name': 'Jack', 'age': 26}  # ✅ Fixed comma here

# Access values
print(my_dict['name'])
print(my_dict.get('age'))

# Modify value
my_dict['age'] = 27
print(my_dict)

# Add new item
my_dict['address'] = 'Downtown'
print(my_dict)

# Remove an item
my_dict.pop('age')
print(my_dict)

# Access specific item
print("Address :", my_dict.get('address'))

# Clear all items
my_dict.clear()
print(my_dict)
