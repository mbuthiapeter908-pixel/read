# File Read & Write Challenge + Error Handling Lab

def modify_file():
    # Ask user for filename
    filename = input("Enter the filename to read: ")

    try:
        # Try opening the file for reading
        with open(filename, "r") as file:
            content = file.read()

        # Modify the content (example: make everything uppercase)
        modified_content = content.upper()

        # Create a new filename for output
        new_filename = "modified_" + filename

        # Write modified content to new file
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"✅ File modified successfully! Saved as {new_filename}")

    except FileNotFoundError:
        print("❌ Error: The file was not found.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")


# Run the program
modify_file()
