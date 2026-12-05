# API-Project - Password Awareness Tool

Command-line or terminal program (Python 3, standard library only) that checks whether a password appeared in known data breaches
and shows information about known data breaches.
Student Project, Global API Project. 

Repository: https://github.com/NHcodingoniPad/API-Project

## What it does
- Checks a password against the Have I Been Pwned (HIBP) Pwned Password API.
- The password is typed hidden and hashed locally (SHA-1). Only the first 5 characters of the has are sent to the API. Password and full hash never leave the computer.
- Shows the newest breach and the 10 biggest breaches (HIBP breach catalog, JSON).
- Generates a strong random password (16 characters).
- Saves the results in report files (never containing the password or the hash).
- Shows clear messages for invalid input, no connection, API errors and missing data

## How to run (Installation)
1. Install Python 3 (tested with Python 3.14.7)
2. Open a terminal in the project folder (not IDLE, because the password is hidden)
3. Run: 'python main.py'
4. Choose an option from the menu (1 to 5). Test with the made-up password 'password'

- No packages needed, standard library only

## Sample Mode
- Entered by "python main.py --samples"
- Program reads data from "sample_data/" only

## Example session
- The outputs of an example are saved in files in the "sample_output/" directory

## Modules and Author
- api_client.py {web requests}: -> Niklas 
- password_tools.py {hashing, parsing, rating, generator}: -> Gesa (hashing, parsing, rating), generator adapted by Niklas from code received from Asa
- breach_tools.py {breach catalog processing}: -> Niklas (assigned to Rowan, not delivered before the deadline) 
- main.py {menu, program flow(main()), reports}: -> Asa (Menu)(code was reviewed by Niklas), Niklas (main()), Niklas (Reports assigned to Rowan, not delivered)
- test_tools.py: Gesa (tests for password_tools.py), Niklas (rest)

## Datasources
Data from Have I Been Pwned (https://haveibeenpwned.com). No API key is needed.
Only made-up test data is used. No personal data is stored

## Use of AI
Parts of this project were developed with the help of an AI assistant (Claude by Anthropic). 
It was used for: explaining concepts, suggesting code structure, reviewing code and test cases.
All AI-generated suggestions were reviewed, tested and, where necessary,changed by the team.

## Known Limitations
- "Not found" does not mean that a password is safe.
- Needs internet except the sample mode
- Commandline only
