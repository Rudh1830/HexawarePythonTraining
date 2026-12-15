# Create a hash table with 5 empty slots
table_size = 5
hash_table = [None] * table_size

def simple_hash(emp_id):
    return emp_id % table_size

# Insert data using the hash function
employees = [(101, "Anu"), (102, "Ravi"), (103, "Kiran")]

for emp_id, name in employees:
    index = simple_hash(emp_id)
    hash_table[index] = name
    print(f"ID {emp_id} -> hashed to index {index} -> stored '{name}'")

print("\nHash Table:", hash_table)

# Instant lookup without looping
search_id = 103
lookup_index = simple_hash(search_id)
print(f"\nLookup ID {search_id}: Found '{hash_table[lookup_index]}' directly at index {lookup_index}")
