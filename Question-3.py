# Dictionary: Sort a Dictionary by Keys and Values

sample_dict = {
    'banana': 'yellow',
    'apple': 'red',
    'grape': 'purple',
    'kiwi': 'green',
}

sorted_by_keys = dict(sorted(sample_dict.items()))
sorted_by_values = dict(sorted(sample_dict.items(), key=lambda item: item[1]))

print("Original Dictionary:", sample_dict)
print("Sorted by Keys:", sorted_by_keys)
print("Sorted by Values:", sorted_by_values)
