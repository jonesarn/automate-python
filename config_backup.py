import main

from netmiko import ConnectHandler
import os


# Create a backup function
def config_backup(device):
    os.makedirs("backups", exist_ok=True)
    return os.makedirs("backups", exist_ok=True)


# Establish an SSH Connection
def establish_ssh_connection(device):
    connection = ConnectHandler(**device)
    return connection

# running-config

#Save config

#git-backup