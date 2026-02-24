Here’s a simple Python program that calculates your age based on your birthdate:

```python
from datetime import datetime

# Function to calculate age
def calculate_age(birthdate):
    # Get the current date
    today = datetime.today()
    # Calculate the age
    age = today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))
    return age

# Input: Enter birthdate in format YYYY-MM-DD
birthdate_str = input("Enter your birthdate (YYYY-MM-DD): ")
birthdate = datetime.strptime(birthdate_str, "%Y-%m-%d")

# Calculate and print the age
age = calculate_age(birthdate)
print(f"You are {age} years old.")
```

### How it works:

* The program takes a birthdate input in the format `YYYY-MM-DD`.
* It then calculates the difference between today's date and the birthdate.
* The result is your age in years.

You can run this script on your local machine or in a Python environment to calculate your age!
