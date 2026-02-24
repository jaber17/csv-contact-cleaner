"""
CSV Contact Data Cleaner and Validator

This script reads a messy CSV file containing contact information,
cleans and validates each field, then outputs:
1. clean_data.csv - All valid contacts
2. errors.txt - Detailed error report for invalid contacts

Author: Ahmed Jaber Choudhury
Date: 23rd February 2026
"""

import csv

# ===== CLEANING FUNCTIONS =====
# These functions clean raw data from the CSV

def clean_name(name):
    """Remove extra spaces and capitalize properly (Title Case)"""
    name = name.title().strip()
    return name

def validate_name(name):
    """Check if name is valid: not empty and at least 2 characters"""
    errors = []
    
    if not name:
        errors.append("Name is Missing")
    elif len(name) < 2:
        errors.append("Name is too short")

    return errors

def clean_email(email):
    """Normalize email: lowercase and remove spaces"""
    email = email.lower().strip()
    return email

def validate_email(email):
    """
    Validate email format:
    - Must have exactly one @
    - Must have domain with dot
    - Cannot start/end with dot
    """
    errors = []
    
    if not email:
        errors.append("Email is Missing")
        return errors
    
    # Check @ exists
    if "@" not in email:
        errors.append("Missing @")
        return errors
    
    # Split by @ to check structure
    parts = email.split("@")
    
    # Check exactly one @
    if len(parts) != 2:
        errors.append("Email must have exactly one @")
        return errors
    
    local_part, domain = parts
    
    # Check local part (before @)
    if not local_part:
        errors.append("Email cannot start with @")
    elif len(local_part) < 1:
        errors.append("Email name too short")
    
    # Check domain (after @)
    if not domain:
        errors.append("Email must have domain after @")
    elif "." not in domain:
        errors.append("Domain must have a dot")
    elif domain.startswith(".") or domain.endswith("."):
        errors.append("Domain cannot start or end with dot")
    elif len(domain) < 3:
        errors.append("Domain too short")
    
    return errors

def clean_phone(phone):
    """Extract only digits from phone number"""
    digits = ""
    
    for char in phone:
        if char.isdigit():
            digits = digits + char
    return digits

def validate_phone(phone):
    """Check if phone number exists and has at least 10 digits"""
    errors = []

    if not phone:
        errors.append("Phone Number is Missing")
    elif len(phone) < 10:
        errors.append("Phone Number is not long enough")
    return errors

def clean_age(age_text):
    """
    Convert age text to integer
    Returns: integer if valid, None if invalid
    """
    try:
        age_num = int(age_text)
        return age_num
    except ValueError:
        return None

def validate_age(age):
    """
    Validate age is in acceptable range (18-120)
    Age of None means conversion failed
    """
    errors = []

    if age is None:
        errors.append("Age is invalid")
    elif age < 0:
        errors.append("Age can't be below zero")
    elif 0 < age < 18:
        errors.append("Must be 18 or older")
    elif age > 120:
        errors.append("Age is out of Range")

    return errors

# ===== MAIN PROCESSING =====

clean_contacts = []     # Store valid contacts
error_contacts = []     # Store invalid contacts with error details

# Read and process the CSV file
with open("messy_contacts.csv", "r") as file:
    reader = csv.DictReader(file)
    
    # Process each row (enumerate starts at 2 because row 1 is headers)
    for row_num, row in enumerate(reader, start=2):
        all_errors = []  # Collect all errors for this row
        
        # Clean each field using cleaning functions
        cleaned_name = clean_name(row.get("Name", ""))
        cleaned_email = clean_email(row.get("Email", ""))
        cleaned_phone = clean_phone(row.get("Phone", ""))
        cleaned_age = clean_age(row.get("Age", ""))

        # Validate each cleaned field
        all_errors.extend(validate_name(cleaned_name))
        all_errors.extend(validate_email(cleaned_email))
        all_errors.extend(validate_phone(cleaned_phone))
        all_errors.extend(validate_age(cleaned_age))

        # Create cleaned row dictionary
        clean_row = {
            "Name": cleaned_name,
            "Email": cleaned_email,
            "Phone": cleaned_phone,
            "Age": cleaned_age
        }

        # Decide if row is valid or has errors
        if all_errors:
            # Row has errors - add to error list with details
            error_contacts.append({
                "row": row_num,
                "errors": all_errors,
                "data": clean_row
            })
            print(f"❌ Row {row_num}: {', '.join(all_errors)}")
        else:
            # Row is valid - add to clean list
            clean_contacts.append(clean_row)
            print(f"✓ Row {row_num} is Valid")

# ===== OUTPUT FILES =====

# Write valid contacts to CSV
with open("clean_data.csv", "w", newline="") as file:
    fieldnames = ['Name', 'Email', 'Phone', 'Age']
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(clean_contacts)

# Write error report to text file
with open("errors.txt", "w") as file:
    file.write("ERROR REPORT\n")
    file.write("=" * 50 + "\n\n")

    for err in error_contacts:
        file.write(f"Row {err['row']}: {err['errors']}\n")
        file.write(f"Data: {err['data']}\n\n")

# ===== SUMMARY =====

# Print processing summary
print(f"\n{'='*50}")
print(f"✓ Total Rows Processed: {len(clean_contacts) + len(error_contacts)}")
print(f"✓ Clean contacts: {len(clean_contacts)}")
print(f"❌ Error contacts: {len(error_contacts)}")
print(f"\n✓ Clean data saved to: clean_data.csv")
print(f"✗ Error report saved to: errors.txt")
print(f"{'='*50}")