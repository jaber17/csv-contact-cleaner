# CSV Contact Data Cleaner

A Python automation tool that cleans and validates messy contact data from CSV files.

## Problem It Solves

Manual data entry results in inconsistent formatting:
- Mixed case emails and names
- Phone numbers with different formats (dashes, parentheses, dots)
- Invalid or missing data
- Ages out of acceptable range

This script automatically cleans all data and generates detailed error reports for entries that can't be fixed.

## Features

✅ **Data Cleaning:**
- Standardizes name capitalization
- Normalizes email addresses (lowercase, trimmed)
- Extracts digits from phone numbers
- Validates and converts ages

✅ **Data Validation:**
- Checks for missing required fields
- Validates email format (@ and . present, proper structure)
- Ensures phone numbers have 10+ digits
- Validates age range (18-120)

✅ **Error Reporting:**
- Separates valid from invalid data
- Generates detailed error report with row numbers
- Preserves original data for review
- Professional summary output

## How to Use

### 1. Prepare Your Data

Create a CSV file with these columns: `Name`, `Email`, `Phone`, `Age`

Example (`messy_contacts.csv`):
```csv
Name,Email,Phone,Age
john doe,JOHN@GMAIL.COM,123-456-7890,25
JANE SMITH,  jane@YAHOO.com  ,(555) 123-4567,30
```

### 2. Run the Script
```bash
python final_csv_cleaner.py
```

### 3. Check the Results

**Output files:**
- `clean_data.csv` - All valid, cleaned contacts
- `errors.txt` - Detailed report of problematic entries

**Console output:**
```
✓ Row 2 is Valid
❌ Row 4: Name is Missing, Age is invalid
...
==================================================
✓ Total Rows Processed: 6
✓ Clean contacts: 2
❌ Error contacts: 4
✓ Clean data saved to: clean_data.csv
✗ Error report saved to: errors.txt
==================================================
```

## Technical Details

**Language:** Python 3.14.3
**Libraries:** csv (built-in)
**Lines of Code:** ~200

**Functions:**
- `clean_name()` - Capitalize and trim names
- `clean_email()` - Normalize email format
- `clean_phone()` - Extract digits only
- `clean_age()` - Convert to integer with error handling
- `validate_name()` - Check name requirements
- `validate_email()` - Verify email format (structural validation)
- `validate_phone()` - Ensure phone has 10+ digits
- `validate_age()` - Check age range (18-120)

## Why This Matters

Most CSV cleaners fail silently or crash on bad data. This tool:
1. **Never loses data** - invalid entries are reported, not deleted
2. **Provides context** - error reports show exactly what's wrong
3. **Separates concerns** - cleaning and validation are independent
4. **Quality-focused** - built with QA principles from manufacturing and tech experience

This is how automation should work: reliable, transparent, and maintainable.

## Real-World Applications

- CRM data imports
- Marketing email list cleaning
- User registration data validation
- Survey response processing
- Any system requiring clean contact data

## What I Learned

Building this project taught me:
- Function design for reusability
- Error handling patterns in Python
- CSV file I/O operations
- Data validation strategies
- Professional code organization and documentation

## Next Improvements

- [ ] Add support for international phone formats
- [ ] Regex-based email validation
- [ ] Handle multiple CSV files in batch
- [ ] Add configuration file for validation rules
- [ ] GUI interface for non-technical users

## Author

**Ahmed Jaber Choudhury**
- QA Analyst → Automation Engineer
- Ex-Meta | Ex-Microsoft | RPA Consultant  
- Building automation tools in public

📧 ajaberc@gmail.com
💼 [LinkedIn](https://www.linkedin.com/in/jaber17/)
📍 Finland 🇫🇮

## License

MIT License - Feel free to use and modify for your projects!

---

*Built in 4 days as part of my automation engineering journey.*
*Follow along on [LinkedIn](https://www.linkedin.com/in/jaber17/) for weekly updates.*
