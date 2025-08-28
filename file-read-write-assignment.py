def modify_line(line):
    # Example modification: reverse each line
    return line[::-1]

try:
    # Ask user for input file name
    input_filename = input("Enter the name of the file to read: ")

    # Try opening the input file
    with open(input_filename, 'r') as infile:
        lines = infile.readlines()

    # Modify the content
    modified_lines = [modify_line(line) for line in lines]

    # Ask for output file name
    output_filename = input("Enter the name of the file to write to: ")

    # Write to output file
    with open(output_filename, 'w') as outfile:
        outfile.writelines(modified_lines)

    print(f"✅ File saved as '{output_filename}'.")

except FileNotFoundError:
    print("❌ Error: File not found.")
except PermissionError:
    print("❌ Error: You don't have permission to read the file.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
