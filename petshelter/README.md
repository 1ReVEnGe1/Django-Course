# Pet Shelter

Extract the ZIP and open a terminal in the petshelter folder. Use Python 3.9 or newer.

## Windows

```powershell
py -m pip install -r requirements.txt
py main.py
```

On Linux or macOS, use python3 in place of py. Rich adds colored tables and messages.
If Rich is unavailable, the same menu works in plain text.

## Using the menu

- Add a Dog, Cat, Bird or Dinosaur. Ages are whole years, including zero.
- Show Animals lists all records. Select a row to see details and optionally remove an available animal.
- Search accepts part of a name or an exact species, ignoring case.
- Adopt Animal uses the national ID to find an existing adopter or register a new one.
  Use 10 digits for the ID and 11 digits starting with 09 for mobile numbers.
  These checks validate format only. Use fictional data for demonstrations.
- Each adopter may have up to nine animals. Returning one frees a slot.
- Enter /back at any prompt to cancel. Option 8 ends the session.

Records stay in memory until exit. The operation log (shelter.log) keeps timestamps,
operation names and results without names, phone numbers or national IDs.
