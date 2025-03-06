##################################################################################
#                                                                                #
# Quinlan Davis                                                                  #
# COP2002                                                                        #
# 31 October 2024                                                                #
# Reading and Writing Files -                                                    #
# Takes a file of full MAC addresses and returns a seperate file                 #
# with only the OUI portion (Manufacturer)                                       #
#                                                                                #
##################################################################################

def readMAC(filename):
    with open(filename, 'r') as file:
        mac_addresses = file.readlines()
    return [mac.strip() for mac in mac_addresses]

def readOUI(mac_address):
    return mac_address[:8].upper()

def writeOUI(ouis, filename):
    with open(filename, 'w') as file:
        for oui in ouis:
            file.write(oui + "\n")

def main():
    # Prompt user for input and output filenames
    userInputFile = input("Enter the INPUT filename: ")
    userOutputFile = input("Enter the OUTPUT filename: ")

    # Process MAC addresses
    mac_addresses = readMAC(userInputFile)
    ouis = [readOUI(mac) for mac in mac_addresses]

    # Write OUIs to output file
    writeOUI(ouis, userOutputFile)
    print("OUI have been successfully compiled.")

if __name__ == "__main__":
    main()
