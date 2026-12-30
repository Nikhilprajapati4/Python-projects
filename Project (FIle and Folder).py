import os
from os import path
from pathlib import Path


def Create_folder() :

    try :
        folder_name = input("Enter the name of the folder to create: ")
        os.makedirs(rf"D:\{folder_name}")
        print(f"Folder '{folder_name}' created successfully.")
        print("Do you want to create a file in this folder? (yes/no)")
        choice = input().lower()
        if choice == "yes":
            file_name = input("Enter the name of the file to create: ")
            file_path = Path(folder_name) / file_name
            file_path = Path(rf"D:\{folder_name}") / file_name
            print(f"File path: {file_path}")
            with open(file_path, 'w') as f:
                content = input("Enter the content for the file: ")
                f.write(content)
            print(f"File '{file_name}' created successfully in folder '{folder_name}'.")

        else :
            print("Oky Thankyou No file is created.")
    except FileExistsError:
        print(f"Folder '{folder_name}' already exists. Please choose a different name.")


#_______________________________________________________________________________________________________________

input_choice = input("Enter your choice (1-4): ")

if input_choice == "1": 
    Create_folder()
