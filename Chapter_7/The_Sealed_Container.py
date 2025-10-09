
#### Create ####
coordinates = (10, 25) # Represents an (x, y) point
print(f"Coordinates: {coordinates}")
# Output: Coordinates: (10, 25)

rgb_color = (255, 0, 0) # Represents red
print(f"RGB color: {rgb_color}")
# Output: RGB color: (255, 0, 0)


#### Access: ####
x_value = coordinates[0]
print(f"The x-coordinate is: {x_value}")
# Output: The x-coordinate is: 10

red_value = rgb_color[0]
print(f"The red component is: {red_value}")
# Output: The red component is: 255



#### Attempting to Change (will cause an error!):####
#This line below would cause an error:
coordinates[0] = 15 
print("Trying to change tuple...")
print(coordinates)
# Output: You'd get a TypeError because tuples are unchangeable.





