
import csv
import json
import yaml

# Our empty list to hold the product data.
product_list = []

# Open the CSV file and read it.
with open('products.csv', mode='r') as csv_file:
    # csv.DictReader automatically maps the column headers to dictionary keys. Genius!
    csv_reader = csv.DictReader(csv_file)
    
    # Loop through each row in the CSV file.
    for row in csv_reader:
        row['Price'] = float(row['Price'])
        row['In_Stock'] = row['In_Stock'].lower() == 'true'
        
        # Add the cleaned-up dictionary to our list.
        product_list.append(row)

print("Data successfully loaded and cleaned from CSV.")
print(product_list)



# Save the product data as a JSON file.
with open('products.json', 'w') as json_file:
    # Use json.dump() to write the list of dictionaries to the file.
    # The 'indent=4' makes the output beautiful and readable.
    json.dump(product_list, json_file, indent=4)

print("Transformed data saved to products.json.")
print(json.dumps(product_list, indent=4))



# Read the YAML configuration file.
with open('config.yaml', 'r') as yaml_file:
    # yaml.safe_load() parses the YAML file into a Python dictionary.
    config = yaml.safe_load(yaml_file)

print("\nBot configuration loaded:")
print(config)




