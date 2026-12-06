# Day 29 - Password Manager App
Author: Vindhya Hasini

## Description
A simple desktop Password Manager built using Tkinter and Python. This application allows users to generate random
passwords, save website login credentials, and automatically copy generated passwords to the clipboard.

## Files in this directory
| File Name | About | Status |
| --------- | ----- | ------ |
| main.py | Contains the code for the complete app | ✅ Completed |
| game_assets | Folder that contains images of the app | ✅ Completed |
| data.txt | A text file that stores the app data | ✅ Completed |

## Concepts Learned
* Tkinter GUI development
* Tkinter widgets
* grid() attributes like columnspan and sticky
* Entry widget methods like get(), insert() and delete()
* Message boxes from the messagebox module
* Clipboard copy feature from the Pyperclip module
* List comprehensions
* The random module
* File Handling
* String manipulation using join() method

## Features
* Random Password Generation
* Credential Management
* Input Validation through warning dialog
* Confirmation Dialog
* Local Data Storage in data.txt file
* Automatic Clipboard Copy user Pyperclip module

## Future Upgrade Ideas
* Implement a search functionality to retrieve stored credentials
* Add password visibility controls
* Introduce stronger password generation options
* Improve data storage by implementing encryption

## Key Takeaways
This project helped strengthen my understanding of Python GUI development, list comprehensions and file handling.

Aligning all the Tkinter widgets onto the app screen helped me explore new attributes in the grid function, like
columnspan and sticky. 

Messagebox module helped me learn how to create dialog boxes or pop-ups on the window. I explored a few different
functions that I look forward to use while upgrading old projects or working with new ones.

The Pyperclip module taught me how to implement copying to and pasting from the clipboard.

List comprehension was particularly interesting as it helped me refactor multiple lines of code while making an older 
project like password generation feel more concise and readable.

## Preview
Startup Page:

![App Startup Screen](game_assets/App%20Startup%20Screen.png)


Confirmation dialog for saving credentials:

![Confirmation Dialog](game_assets/Confirmation%20Dialog.png)


Warning dialog for input validation:

![Warning Dialog](game_assets/Warning%20Dialog.png)

## Note
This project was completed as a part of Dr. Angela Yu's 100 Days of Code: The Complete Python Pro Bootcamp.

All future upgrades will be personal implementations
