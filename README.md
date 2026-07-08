Password Strength Checker

This is a simple Python script to check how secure a password is before using it.

What it does

It takes a password and runs it through a few basic checks to see if it meets safe standards. Specifically, it looks for a couple of things:

It has to be at least 8 characters long.

It strictly requires at least one uppercase letter and one number to pass.

It scores the password from 0 to 4 based on character variety: lowercase, uppercase, numbers, and symbols.

If your password passes the baseline requirements but misses out on special characters, the script will give you a quick tip on how to make it stronger.

How to run it

Make sure you have Python installed, then follow these steps:

Save the code into a file named password_checker.py

Open your terminal, navigate to that folder, and run:
python password_checker.py

Type in whatever password you want to test. If you want to close the program, just type exit.
