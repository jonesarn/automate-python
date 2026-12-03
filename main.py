from interface_status import interface_status
from getpass import getpass # this will hide the password as you type it
# 1. Enter the lab device's IP address, username, and device type.
def get_device():
    host = input("Enter the lab device's IP address: ")
    username = input("Enter the username: ")
    password = getpass("Enter the password: ")
    return {
            "device_type": "cisco_ios",
            "host": host,
            "username": username,
            "password": password
        }

if __name__ == "__main__":
    cisco_device = get_device()
    
