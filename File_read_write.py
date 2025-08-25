# File Read & Write Challenge

# Read from original file and write modified content to new file
try:
    with open("input.txt", "r") as infile:
        content = infile.read()

    # Example modification: convert all text to uppercase
    modified_content = content.upper()

    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("File has been read and written successfully!")

except FileNotFoundError:
    print("The file 'input.txt' does not exist.")
except IOError:
    print("An error occurred while reading or writing the file.")
