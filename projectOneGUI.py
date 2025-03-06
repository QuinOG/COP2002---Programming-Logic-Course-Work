##################################################################################
#                                                                                #
# Quinlan Davis                                                                  #
# COP2002                                                                        #
# 23 October 2024                                                                #
# Port/Protocol Study Game 2.0 -                                                 #
# Select a gamemode and begin testing your knowlegde on                          #
# commonly used port numbers or protocols!                                       #
#                                                                                #
##################################################################################

import random
import PySimpleGUI as sg

port_protocols = {
    20: "FTP",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    67: "DHCP",
    68: "DHCP",
    80: "HTTP",
    110: "POP3",
    137: "NetBIOS",
    139: "NetBIOS",
    143: "IMAP",
    161: "SNMP",
    162: "SNMP",
    389: "LDAP",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP"
}

def generate_protocol(window):
    # Randomly select a port number from the dictionary keys
    port = random.choice(list(port_protocols.keys()))
    # Update the question displayed on the window
    window['-QUESTION-'].update(f"What is the protocol for port {port}?")
    return port

def generate_port(window):
    # Randomly select a protocol from the dictionary values
    protocol = random.choice(list(port_protocols.values()))
    # Update the question displayed on the window
    window['-QUESTION-'].update(f"What is the port number for protocol {protocol}?")
    return protocol

def check_protocol_answer(port, answer):
    # Compare the user's answer to the correct protocol
    return answer.upper() == port_protocols[port]

def check_port_answer(protocol, answer):
    try:
        # Convert the user's answer to an integer
        answer_int = int(answer)
        # Find all port numbers that match the given protocol
        correct_ports = [port for port, proto in port_protocols.items() if proto == protocol]
        # Check if the user's answer is one of the correct port numbers
        return answer_int in correct_ports
    except ValueError:
        # If the answer isn't a number, return False
        return False

light_mode_theme = 'SystemDefault'
dark_mode_theme = 'DarkBlack'

current_theme = light_mode_theme
sg.theme(current_theme)

# Simple GUI for User Experience
def create_window(theme):
    sg.theme(theme)
    layout = [
        [sg.Text("Select Your Gamemode:"), sg.Button('Ports'),sg.Text("or"), sg.Button('Protocols')],
        [sg.Text("", key='-QUESTION-', size=(50, 1), font=("Helvetica", 12, "bold"))],
        [sg.Text("Answer:"), sg.InputText(key='-ANSWER-')],
        [sg.Button('Submit', bind_return_key=True), sg.Button('Exit')],
        [sg.Text("", key='-RESULT-', size=(50, 1))],
        [sg.Text("Streak: 0", key='-STREAK-', size=(20, 1)),
        sg.Button("Toggle Light/Dark Mode", key='-TOGGLE-'),sg.Text("- Caution: Resets Streak!")]
    ]
    return sg.Window("Port Study Guide:", layout, finalize=True)

window = create_window(current_theme)

# Variables to track the current game mode, question, and streak
current_mode = None
current_question = None
streak = 0

while True:
    event, values = window.read()

    # SG requires new window to be open to display a different theme
    if event == '-TOGGLE-':
        # Switch themes
        current_theme = dark_mode_theme if current_theme == light_mode_theme else light_mode_theme
        
        # Close the current window
        window.close()
        
        # Create a new window with the updated theme
        window = create_window(current_theme)

    if event == sg.WIN_CLOSED or event == 'Exit':
        break

    if event == 'Ports':
        current_mode = 'port'
        current_question = generate_port(window)
        window['-RESULT-'].update("")  # Clear any previous result messages

    elif event == 'Protocols':
        current_mode = 'protocol'
        current_question = generate_protocol(window)
        window['-RESULT-'].update("")  # Clear any previous result messages

    if event == 'Submit':
        answer = values['-ANSWER-'].strip()  # Get the answer and format
        if not answer:
            window['-RESULT-'].update("Please provide an answer.")
            continue

        # Check the answer based on the current mode
        if current_mode == 'protocol' and current_question is not None:
            # Check if the answer is correct for identifying a protocol
            if check_protocol_answer(current_question, answer):
                window['-RESULT-'].update("Correct answer!")
                streak += 1  # Increase the streak count for a correct answer
            else:
                window['-RESULT-'].update(f"Incorrect. The correct answer is {port_protocols[current_question]}.")
                streak = 0  # Reset the streak count for an incorrect answer
            current_question = generate_protocol(window)  # Get a new question

        elif current_mode == 'port' and current_question is not None:
            # Check if the answer is correct for identifying a port number
            if check_port_answer(current_question, answer):
                window['-RESULT-'].update("Correct answer!")
                streak += 1
            else:
                correct_ports = [port for port, proto in port_protocols.items() if proto == current_question]
                window['-RESULT-'].update(f"Incorrect. The correct answer is {', '.join(map(str, correct_ports))}.")
                streak = 0
            current_question = generate_port(window)  # Get a new question

        else:
            window['-RESULT-'].update("Please select a test mode first.")  # Prompt to select a mode


        window['-STREAK-'].update(f"Streak: {streak}")
        window['-ANSWER-'].update("")

window.close()
