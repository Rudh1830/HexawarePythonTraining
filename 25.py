# Declare a global variable outside the function
global_var = 10

def scope_demo():
    # Declare 'global_var' as global BEFORE using it in the function
    global global_var
    
    # Declare a local variable inside the function
    local_var = 20
    
    print("Inside function - Local variable:", local_var)
    print("Inside function - Global variable (before modification):", global_var)
    
    # Modify the global variable
    global_var = 50
    print("Inside function - Global variable (after modification):", global_var)

# Display global variable before calling the function
print("Outside function - Global variable (initially):", global_var)

# Call the function
scope_demo()

# Display global variable after function execution to confirm the change
print("Outside function - Global variable (after function call):", global_var)
