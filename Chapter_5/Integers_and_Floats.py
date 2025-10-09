
#Our fixed costs for iPhone32 production are whole numbers (integers)
research_and_development_cost = 5000000
marketing_cost = 800000

# The per-unit cost for a specific component is a decimal (float)
component_cost_per_unit = 55.50

# The number of units we plan to produce is a whole number
units_produced = 250000

# Now, let's do some math with our variables!
total_fixed_cost = research_and_development_cost + marketing_cost
total_component_cost = component_cost_per_unit * units_produced

# We can also add a bulk discount (a float)
bulk_component_discount = 50000.00

# Let's calculate the final cost.
# The result will automatically be a float because of the decimal in `total_component_cost`.
final_production_cost = total_fixed_cost + total_component_cost - bulk_component_discount

print(f"Total fixed cost: ${total_fixed_cost}")
print(f"Total component cost: ${total_component_cost}")
print(f"Final cost of iPhone32 production: ${final_production_cost}")