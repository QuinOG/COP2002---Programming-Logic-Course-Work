##################################################################################
#                                                                                #
# Quinlan Davis                                                                  #
# COP2002                                                                        #
# 22 September 2024                                                              #
# MAC Manufacturer Identifier -                                                  #
# Takes a user input and uses an if statement to evaluate which                  #
# manufacturer a NIC would have been made by based on the 6 hex digits provided. #
#                                                                                #
##################################################################################

def main():
    print("-----------------------")
    print("MAC Manufacturer Program")
    print("-----------------------")
    print("")

    userInput = input("Enter the first 6 hex digits of the MAC address (formatted as XX:XX:XX): ")

    if userInput == "00:00:17":
        print(f"NIC with a MAC address of {userInput} are manufactured by Oracle.")
    elif userInput == "00:07:E9":
        print(f"NIC with a MAC address of {userInput} are manufactured by Intel.")
    elif userInput == "04:27:28":
        print(f"NIC with a MAC address of {userInput} are manufactured by Microsoft.")
    elif userInput == "04:26:65":
        print(f"NIC with a MAC address of {userInput} are manufactured by Apple.")
    elif userInput == "04:33:89":
        print(f"NIC with a MAC address of {userInput} are manufactured by Huawei.")
    elif userInput == "00:00:0C":
        print(f"NIC with a MAC address of {userInput} are manufactured by Cisco.")
    else:
        print(f"Not valid value or not found")

if(__name__=="__main__"):
    main()