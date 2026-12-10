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
def get_running_config(connection):
    running_config = connection.send_command("show running-config")
    return running_config

#Save config
def save_config_to_file(device, running_config):
    filename = f"backups/{device['host']}_running_config.txt"
    with open(filename, "w") as file:
        file.write(running_config)
    print(f"Running configuration for {device['host']} saved to {filename}")

#git-backup
def git_backup(device, running_config):
    filename = f"backups/{device['host']}_running_config.txt"
    with open(filename, "w") as file:
        file.write(running_config)
    print(f"Running configuration for {device['host']} saved to {filename}")