import time

start_time = time.time()

# Available resources (capacity and cost per unit)
resources = {
    "CPU": {"capacity": 100, "cost": 5},
    "Memory": {"capacity": 200, "cost": 3},
    "Storage": {"capacity": 500, "cost": 2},
    "Bandwidth": {"capacity": 300, "cost": 4}
}

# User tasks with requirements
tasks = {
    "Task1": {"CPU": 20, "Memory": 50, "Storage": 100, "Bandwidth": 40},
    "Task2": {"CPU": 30, "Memory": 40, "Storage": 120, "Bandwidth": 50},
    "Task3": {"CPU": 25, "Memory": 30, "Storage": 80, "Bandwidth": 60}
}

allocation = {}
total_cost = 0

output = []

output.append("CLOUD RESOURCE ALLOCATION\n")

# Display resources
output.append("Available Resources:\n")
for r, v in resources.items():
    line = f"{r} -> Capacity: {v['capacity']} Cost per unit: {v['cost']}"
    output.append(line)

# Display tasks
output.append("\nUser Tasks Requirements:\n")
for t, req in tasks.items():
    line = f"{t}: {req}"
    output.append(line)

# Allocation process
output.append("\nAllocation Process:\n")

for task, req in tasks.items():
    allocation[task] = {}
    for r in resources:
        required = req[r]
        available = resources[r]["capacity"]

        if available >= required:
            allocation[task][r] = required
            resources[r]["capacity"] -= required
            cost = required * resources[r]["cost"]
            total_cost += cost

            output.append(
                f"{task} allocated {required} units of {r} (Cost {cost})"
            )
        else:
            allocation[task][r] = 0
            output.append(
                f"{task} cannot fully allocate {r}"
            )

# Final allocation
output.append("\nFinal Allocation Plan:\n")
for task, alloc in allocation.items():
    output.append(f"{task} -> {alloc}")

output.append(f"\nTotal Minimum Cost: {total_cost}")

# Time complexity
output.append("\nTime Complexity: O(n log n + nm)")

end_time = time.time()
output.append(f"Execution Time: {end_time - start_time:.6f} seconds")

# Display output
for line in output:
    print(line)

# Save to file
with open("cloud_resource_allocation_output.txt", "w") as f:
    for line in output:
        f.write(line + "\n")