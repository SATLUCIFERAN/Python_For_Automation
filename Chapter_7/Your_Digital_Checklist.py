
##### Create: #####
my_tasks = ["write chapter", "edit draft", "publish book"]
print(f"Initial tasks: {my_tasks}")
# Output: Initial tasks: ['write chapter', 'edit draft', 'publish book']

#### Access: ####
first_task = my_tasks[0] 
print(f"The first task is: {first_task}")
# Output: The first task is: write chapter


#### Add: ####
my_tasks.append("research new topics")
print(f"After adding a task: {my_tasks}")
# Output: After adding a task: ['write chapter', 'edit draft', 'publish book', 'research new topics']

#### Remove: ####
my_tasks.remove("edit draft")
print(f"After removing a task: {my_tasks}")
# Output: After removing a task: ['write chapter', 'publish book', 'research new topics']


#### Slicing (Basic):  ####
all_chapters = ["intro", "ch1", "ch2", "ch3", "ch4", "conclusion"]
middle_chapters = all_chapters[2:4] 
print(middle_chapters)
# Output: ['ch2', 'ch3']


#### Slicing (Advanced): ####
# Get all chapters except the first and last using negative indices
all_chapters = ["intro", "ch1", "ch2", "ch3", "ch4", "conclusion"]
core_chapters = all_chapters[1:-1]
print(f"core_chapter:{core_chapters}")
# Output: ['ch1', 'ch2', 'ch3', 'ch4']

# Get every second item from the list
every_other_item = all_chapters[::2]
print(f"every_other_item:{every_other_item}")
# Output: ['intro', 'ch2', 'ch4']

# Reverse the list using a negative step
reversed_list = all_chapters[::-1]
print(f"reveresd_list:{reversed_list}")
# Output: ['conclusion', 'ch4', 'ch3', 'ch2', 'ch1', 'intro']