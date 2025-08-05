def modify_line(line):
    return line.upper()

filename = input("Enter the filename to read: ")
try:
    with open(filename, 'r') as infile:
        lines = infile.readlines()
except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except IOError:
    print(f"Error: The file '{filename}' could not be read.")
else:
    modified_lines = [modify_line(line) for line in lines]
    new_filename = f"modified_{filename}"
    try:
        with open(new_filename, 'w') as outfile:
            outfile.writelines(modified_lines)
        print(f"Modified file written to '{new_filename}'.")
    except IOError:
        print(f"Error: Could not write to '{new_filename}'.")
