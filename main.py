test_dictionary = {'codingal': 3, 'is': 2, 'best': 1, 'for': 2, 'coding': 1}
input_value = input("Enter a value to count in the dictionary: ")
user_value = str(input_value) 
count = 0 

for dictionary_value in test_dictionary.values():
    if str(dictionary_value) == user_value: 
        count = count + 1 

print("The count is:", count)