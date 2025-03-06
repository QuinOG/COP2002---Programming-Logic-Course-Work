##################################################################################
#                                                                                #
# Quinlan Davis                                                                  #
# COP2002                                                                        #
# 27 September 2024                                                              #
# MAC Manufacturer Identifier 2.0 -                                              #
# Takes a user input and uses an if statement to evaluate which                  #
# manufacturer a NIC would have been made by based on the 6 hex digits provided. #
#                                                                                #
##################################################################################

def main():
    print("-----------------------------")
    print("MAC Manufacturer Program 2.0")
    print("-----------------------------")

    active = True
    while active:
        userInput = input("\nEnter the first 6 hex digits of the MAC address (formatted as XX:XX:XX): ")

        if userInput == "00:00:17":
            maker = "Oracle"
        elif userInput == "00:07:E9":
            maker = "Intel"
        elif userInput == "04:27:28":
            maker = "Microsoft"
        elif userInput == "04:26:65":
            maker = "Apple"
        elif userInput == "04:33:89":
            maker = "Huawei"
        elif userInput == "00:00:0C":
            maker = "Cisco"
        else:
            maker = "A company not supported by this program yet"

        print(f"\nNetwork cards beginning with {userInput} are manufactured by {maker}.\n")

        # List of possible user entries for "Y"
        no_commands = [
            "n", "N", "No", "NO", 
            "exit", "EXIT", "quit", "QUIT", 
            "leave", "LEAVE", "stop", "STOP", 
            "never", "NEVER", "nah", "NAH"
        ]
        
        # List of possible user entries for "N"
        yes_commands = [
            "y", "Y", "Yes", "YES", 
            "yeah", "YEAH", "yep", "YEP", 
            "sure", "SURE", "absolutely", "ABSOLUTELY", 
            "affirmative", "AFFIRMATIVE", "okay", "OKAY"
        ]

        # while loop to evaluate if user input positive or negative value
        while True:
            breakUserInput = input("Would you like to enter another value? (Y/N): ")

            if breakUserInput in no_commands:
                active = False
                print("\nThank you for using the program!\n")
                break
            elif breakUserInput in yes_commands:
                active = True
                break
            else:
                print("\nInvalid input, please try again!")

if(__name__=="__main__"):
    main()