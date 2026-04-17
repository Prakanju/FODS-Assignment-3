
import os

src  = input("Enter source file name: ")
dest = input("Enter destination file name: ")

if os.path.isfile(dest):
    print(f"Error: '{dest}' already exists. Cannot overwrite.")
else:
    try:
        with open(src, 'r') as infile:
            data = infile.read()

        with open(dest, 'w') as outfile:
            outfile.write(data)

        print(f"\nFile copied from '{src}' to '{dest}' successfully!")

    except FileNotFoundError:
        print(f"Error: Source file '{src}' was not found.")
    except Exception as err:
        print(f"Unexpected error: {err}")
