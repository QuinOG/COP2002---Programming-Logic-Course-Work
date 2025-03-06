##################################################################################
#                                                                                #
# Quinlan Davis                                                                  #
# COP2002                                                                        #
# 23 October 2024                                                                #
# MAC Manufacturer Identifier 3.0 -                                              #
# Takes a 12 or 6 digit MAC address as user input then returns the               #
# corresponding manufacturer based on the first 6 digits (OUI number)            #
#                                                                                #
##################################################################################

def getOUI(mac_address):
    # OUI logic: checks if length is greater than 8 then checks for proper formatting,
    # returning the first 8 characters if so, and all G's if not (Invalid)
    if len(mac_address) >= 8 and mac_address[2] == ':' and mac_address[5] == ':':
        return mac_address[:8]
    else:
        return "GG:GG:GG"

def calcMACManufacturer(MAC_Prefix, MAC_Manufacturer, mac_address):
    # Get the OUI from the mac_address using the getOUI function
    oui = getOUI(mac_address)
    
    # Check if the OUI is "GG:GG:GG", which indicates improper formatting
    if oui == "GG:GG:GG":
        return "IMPROPER FORMAT (XX:XX:XX)"
    
    # Look for the OUI in the MAC_Prefix array
    for i in range(len(MAC_Prefix)):
        if MAC_Prefix[i] == oui:
            return MAC_Manufacturer[i]
    
    return "UNKNOWN MANUFACTURER"

def main():
    print("-----------------------------")
    print("MAC Manufacturer Program 3.0")
    print("-----------------------------")

    active = True

    MAC_Manufacturer = [
    "Oracle", "Intel", "Microsoft", "Apple", "Huawei", "Cisco",
    "Samsung", "Sony", "Dell", "HP", "Nokia", "Lenovo", "Asus",
    "Panasonic", "LG", "Motorola", "Xiaomi", "ZTE", "Broadcom",
    "Qualcomm", "Juniper", "Netgear", "TP-Link", "Linksys", "D-Link",
    "ARRIS", "Ericsson", "NVIDIA", "AMD", "IBM", "Siemens"
    ]

    MAC_Prefix = [
    "00:00:17", "00:07:E9", "04:27:28", "04:26:65", "04:33:89", "00:00:0C",
    "00:16:6B", "00:19:C5", "00:21:70", "00:1A:4B", "00:13:E8", "00:26:C7",
    "00:1B:FC", "00:1B:D4", "00:16:6F", "00:0E:9B", "00:1F:3A", "64:09:80",
    "00:10:E3", "00:26:75", "00:13:95", "00:0F:B5", "B0:70:2D", "00:1D:7E",
    "00:0C:41", "00:12:BF", "00:26:B6", "00:21:68", "00:16:76", "00:14:38"
    ]


    while active:
        mac_address = input("\nPlease enter your MAC address (formatted as XX:XX:XX:XX:XX:XX): ")

        # Get the manufacturer using the calcMACManufacturer function
        manufacturer = calcMACManufacturer(MAC_Prefix, MAC_Manufacturer, mac_address)
        print(f"Your MAC Manufacturer is {manufacturer}")

        # Array of common user entries for "N"
        no_commands = [
            "n", "N", "No", "NO", 
            "exit", "EXIT", "quit", "QUIT", 
            "leave", "LEAVE", "stop", "STOP", 
            "never", "NEVER", "nah", "NAH"
        ]
        
        # Array of common user entries for "Y"
        yes_commands = [
            "y", "Y", "Yes", "YES", 
            "yeah", "YEAH", "yep", "YEP", 
            "sure", "SURE", "absolutely", "ABSOLUTELY", 
            "affirmative", "AFFIRMATIVE", "okay", "OKAY"
        ]

        # while loop to evaluate user input
        while True:
            userBreakInput = input("Would you like to enter another value? (Y/N): ")

            if userBreakInput in no_commands:
                active = False
                print("\nThank you for using the program!\n")
                break
            elif userBreakInput in yes_commands:
                active = True
                break
            else:
                print("\nInvalid input, please try again!")

if __name__ == "__main__":
    main()