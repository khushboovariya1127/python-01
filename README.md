# python-01
fundamental booster 
# Interactive Personal Data Collector

A simple Python program that collects personal information from the user, displays the entered data along with its data types and memory addresses, and calculates an approximate birth year.

## Features

- Collects user details:
  - Name
  - Age
  - Height (in meters)
  - Favourite number
- Displays:
  - Entered values
  - Data types
  - Memory addresses using `id()`
- Calculates an approximate birth year based on the user's age.
- Prints a friendly goodbye message.

## Screenshot

![Interactive Personal Data Collector](images/screenshot.png)

## Example Output

```text
welcome to the Interactive Personal Data Collector!

please enter your name: John
please enter your age: 25
please enter your height in meters: 1.75
please enter your favourite number: 7

thank you! here is the information we collected:

name:John,type:<class 'str'>,memory address: 12345678
age:25,type:<class 'int'>,memory address: 87654321
height:1.75,type:<class 'float'>,memory address: 11223344
favourite number: 7,type:<class 'int'>,memory address: 55667788

your birth year is approximately: 2001 based on your age of 25

thank you for using the personal data collector. goodbye!
