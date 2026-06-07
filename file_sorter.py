from pathlib import Path
import shutil

'''
This script sorts files in a specified directory into subdirectories based on their file extensions.
The script creates three subdirectories: "Images", "Documents", and "Misc".
- "Images" will contain files with extensions .jpg, .jpeg, and .png.
- "Documents" will contain files with extensions .pdf, .docx, and .txt.
- "Misc" will contain all other files.
'''
def sort_files(target_path_string):
    # Create the Path object for the target directory
    unsorted_dir = Path(target_path_string)

    # Define target directory paths for images and documents
    images_path = unsorted_dir / "Images"
    documents_path = unsorted_dir / "Documents"
    misc_path = unsorted_dir / "Misc"

    # Create the directories. If they exist, do nothing (exist_ok=True)
    images_path.mkdir(parents=True, exist_ok=True)
    documents_path.mkdir(parents=True, exist_ok=True)
    misc_path.mkdir(parents=True, exist_ok=True)

    # Define the different file extensions and their corresponding target directories
    extension_map = {
        ".jpg": images_path,
        ".jpeg": images_path,
        ".png": images_path,
        ".pdf": documents_path,
        ".docx": documents_path,
        ".txt": documents_path
    }

    # Loop through all the contents in the unsorted directory
    for file in unsorted_dir.iterdir():
        file_ext = file.suffix.lower()  # Get the file extension in lowercase
        # Check if it's a file first (not a directory)
        if file.is_file():
            # Move the file to the appropriate directory based on its extension
            # If the extension is not in the map, move it to the Misc directory
            target_dir = extension_map.get(file_ext, misc_path)
            shutil.move(file, target_dir / file.name)     

        else:
            # If not a file, it's a directory
            print(f"Directory found: {file.name}. Ignoring it and moving on...")

    print("Files have been sorted successfully!")        

if __name__ == "__main__":
    # Example usage: sort files in the "Downloads" directory
    target_directory = input("Enter the path of the directory to sort: ")
    sort_files(target_directory)             
