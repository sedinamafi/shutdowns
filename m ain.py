import os
import platform

def shutdown_system(delay_seconds=0, message="System is shutting down."):
    """
    Initiates a system shutdown.

    Args:
        delay_seconds (int): The delay in seconds before the system shuts down.
                             Defaults to 0 (immediate shutdown).
        message (str): A message to display to the user before shutdown (Windows only).
    """
    system = platform.system()

    if system == "Windows":
        command = f"shutdown /s /t {delay_seconds} /c \"{message}\""
        os.system(command)
        print(f"Windows shutdown command executed: {command}")
    elif system == "Linux" or system == "Darwin":  
        command = f"sudo shutdown -h +{delay_seconds} \"{message}\""
        os.system(command)
        print(f"Linux/macOS shutdown command executed: {command}")
        print("Note: This command requires root privileges (sudo).")
    else:
        print(f"Unsupported operating system: {system}. Cannot initiate shutdown.")

if __name__ == "__main__":
    print("This program demonstrates a system shutdown function.")
    print("WARNING: Executing this will shut down your computer.")

    user_input = input("Do you wish to shut down your computer? (yes/no): ").lower()

    if user_input == "yes":
        try:
            delay = int(input("Enter delay in seconds (e.g., 60 for 1 minute): "))
            shutdown_system(delay_seconds=delay, message="Scheduled shutdown initiated by Python script.")
        except ValueError:
            print("Invalid input for delay. Please enter an integer.")
    else:
        print("Shutdown cancelled.")