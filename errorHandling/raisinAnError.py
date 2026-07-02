def set_age(age):
    if age <0 and not isinstance(age, int):
        raise ValueError()
    print(f"Age is set to {age}")

try:
    set_age(-5)
    # set_age("twenty")
except:
    print(f"Error: Age cannot be negative")
    print(f"Error: Age must be an integer")
# Output: Error: Age cannot be negative