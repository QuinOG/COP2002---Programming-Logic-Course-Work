def extract_oui(input_file, output_file):
    try:
        # Open the input file in read mode
        with open(input_file, 'r') as infile:
            # Open the output file in write mode
            with open(output_file, 'w') as outfile:
                # Read each line (MAC address) from the input file
                for line in infile:
                    # Clean up the line (remove whitespace and newline characters)
                    mac_address = line.strip()
                    
                    # Extract the OUI (first 6 characters without delimiters)
                    # Assuming the MAC format could be 'XX:XX:XX:YY:YY:YY' or 'XXXXXXXXYYYYYY'
                    # Remove delimiters like ":" or "-" if they exist
                    mac_address = mac_address.replace(":", "").replace("-", "")
                    
                    # Only proceed if MAC address length is valid
                    if len(mac_address) >= 6:
                        # Write the first 6 characters (OUI) to the output file
                        outfile.write(mac_address[:6] + '\n')
        
        print(f"OUI extraction successful. Output saved to {output_file}")
    except FileNotFoundError:
        print(f"The file '{input_file}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Prompt the user for input and output file names
input_file = input("Enter the path to the input file containing MAC addresses: ")
output_file = input("Enter the path to save the output file with OUIs: ")

# Run the OUI extraction function
extract_oui(input_file, output_file)
