import PySimpleGUI as sg

# Define themes for light mode and dark mode
light_mode_theme = 'DefaultNoMoreNagging'
dark_mode_theme = 'DarkBlack'

# Start with light mode
current_theme = light_mode_theme
sg.theme(current_theme)

def create_window(theme):
    # Set the theme for the window
    sg.theme(theme)
    
    # Create a fresh layout
    layout = [
        [sg.Text("Toggle Light/Dark Mode Example", key='-TEXT-')],
        [sg.Button("Toggle Light/Dark Mode", key='-TOGGLE-')],
        [sg.Button("Exit")]
    ]
    
    # Create a new window
    return sg.Window("Light/Dark Mode Toggle", layout, finalize=True)

# Create the initial window
window = create_window(current_theme)

# Event loop
while True:
    event, values = window.read()
    
    # Exit the program
    if event == sg.WIN_CLOSED or event == "Exit":
        break
    
    # Toggle light/dark mode
    if event == '-TOGGLE-':
        # Switch themes
        current_theme = dark_mode_theme if current_theme == light_mode_theme else light_mode_theme
        
        # Close the current window
        window.close()
        
        # Create a new window with the updated theme
        window = create_window(current_theme)
    
# Close the window when exiting the loop
window.close()
