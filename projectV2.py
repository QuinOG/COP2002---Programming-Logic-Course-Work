##################################################################################
#                                                                                #
# Quinlan Davis                                                                  #
# COP2002                                                                        #
# 12 December 2024                                                               #
# Port/Protocol Study Game -                                                     #
# Select a gamemode and begin testing your knowlegde on                          #
# commonly used port numbers or protocols!                                       #
#                                                                                #
##################################################################################

import random

class PortProtocolQuiz:

    def __init__(self):
        self.port_protocols = {
            20: "FTP", 21: "FTP", 22: "SSH", 23: "Telnet",
            25: "SMTP", 53: "DNS", 67: "DHCP", 68: "DHCP",
            80: "HTTP", 110: "POP3", 137: "NetBIOS", 139: "NetBIOS",
            143: "IMAP", 161: "SNMP", 162: "SNMP", 389: "LDAP",
            443: "HTTPS", 445: "SMB", 3389: "RDP"
        }



    def quiz_protocol(self):
        while True:
            # Randomly select a port number from the dictionary keys
            port = random.choice(list(self.port_protocols.keys()))
            answer = input(f"\nWhat is the protocol for port {port} (type 'm' to return to Main Menu)? ").strip()

            if answer.lower() == 'm':
                break
            elif answer.upper() == self.port_protocols[port]:
                print("Correct answer!")
            else:
                print(f"Incorrect. The correct answer is {self.port_protocols[port]}.")



    def quiz_port(self):
        while True:
            # Randomly select a protocol from the dictionary values
            protocol = random.choice(list(self.port_protocols.values()))
            answer = input(f"\nWhat is the port number for protocol {protocol} (type 'm' to return to Main Menu)? ").strip()

            if answer.lower() == 'm':
                break

            try:
                answer_int = int(answer)
                correct_ports = [port for port, proto in self.port_protocols.items() if proto == protocol]
                # Check if the user's answer matches any of the correct ports
                if answer_int in correct_ports:
                    print("Correct answer!")
                else:
                    print(f"Incorrect. The correct answers are {', '.join(map(str, correct_ports))}.")
            except ValueError:
                print("Please enter a valid number.")

    def main_menu(self):

        while True:

            print("\nMain Menu:")
            print("1. Given a port number, identify the PROTOCOL.")
            print("2. Given a port protocol, identify a PORT NUMBER.")
            print("3. Exit")

            # Get the user's choice and deal with it
            choice = input("\nChoice: ").strip()

            if choice == "1":
                self.quiz_protocol()
            elif choice == "2":
                self.quiz_port()
            elif choice == "3":
                print("\nExiting the program. Thank you for playing!")
                break
            else:
                print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    quiz_game = PortProtocolQuiz()
    quiz_game.main_menu()