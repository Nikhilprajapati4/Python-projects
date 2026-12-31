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


def get_folders():
    path = input("Enter the path to list folders: ")
    folders = []
    for item in os.listdir(path):

        full_path = os.path.join(path, item)

        if os.path.isdir(full_path):
            folders.append(item)

    print("Folders in the directory:")
    for folder in folders:
        print(f"📁{path}/{folder}")

        
    modify = input("Do you want to modify the folder? (yes/no): ").lower()

    if modify == "yes":
            print("""Choose an option: 1.🖊️ Rename a folder
            2. ✂️ Delete a folder""")

            choices = input("put your choice to modify the folder: ")

            if choices == "1":
                older = input("Enter the name of the folder to modify: ")
                full_path = os.path.join(path, older)
                new_path = input("Enter the new path for the folder: ")
                new_path = new_path.strip('"')
                print(f"New path: {new_path}")
                print(f"Full path: {full_path}")

                os.rename(full_path, new_path)

                print("Folder renamed successfully.")

            elif choices == "2":
                folder_to_delete = input("Enter the name of the folder to delete: ")
                full_path = os.path.join(path, folder_to_delete)
                if os.path.exists(full_path):
                    os.rmdir(full_path)
                    print(f"Folder '{folder_to_delete}' deleted successfully.")
                else:
                    print(f"Folder '{folder_to_delete}' does not exist.")


    elif modify == "no":
        print("No modifications made.")

 

#_______________________________________________________________________________________________________________
print("Choose an option: 1.🖊️ Create a folder\n2.📃 ✂️ List folders and modify\n3. ⚠️ Exit")
input_choice = input("Enter your choice (1-3): ")
if input_choice == "1": 
    Create_folder()
elif input_choice == "2":                   
    get_folders()
else :
    print("😉 ✌️ Exiting the program.")