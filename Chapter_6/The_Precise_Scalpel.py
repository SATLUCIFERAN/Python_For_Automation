
product_code = "ABC-2025-05-30-SHIRT-BLUE"

# Split the string at the hyphens to get a list of parts
parts = product_code.split('-')
print(parts)

# Now we can grab the parts we need by their position in the list
product_type = parts[4]  # The fifth item is 'SHIRT'
product_color = parts[5] # The sixth item is 'BLUE'

# Now we can use f-strings to print a nice, readable summary
print(f"The product type is: {product_type.capitalize()}")
print(f"The product color is: {product_color.capitalize()}")