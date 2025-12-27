# src/cli.py

import os
from system_info import get_device_details


def show_menu():
    print("\nDevice Information CLI")
    print("1. View System Info")
    print("2. View Memory and CPU Usage")
    print("3. View Disk Usage")
    print("4. View Battery Status")
    print("5. View Network Info")
    print("6. Exit")


def menu_option_choice():
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            system_info = get_device_details()
            print("\nSystem Info:")
            print(f"OS: {system_info['OS']}")
            print(f"OS Version: {system_info['OS Version']}")
            print(f"Machine: {system_info['Machine']}")
            print(f"Processor: {system_info['Processor']}")
            print(f"Architecture: {system_info['Architecture']}")
            print(f"Python Version: {system_info['Python Version']}")

        elif choice == "2":
            system_info = get_device_details()
            print("\nMemory and CPU Info:")
            print(f"Total Memory: {system_info['Total Memory']} bytes")
            print(f"Available Memory: {system_info['Available Memory']} bytes")
            print(f"Used Memory: {system_info['Used Memory']} bytes")
            print(f"CPU Usage: {system_info['CPU Usage']}%")

        elif choice == "3":
            system_info = get_device_details()
            print("\nDisk Usage Info:")
            print(f"Total Disk Space: {system_info['Total Disk Space']} bytes")
            print(f"Used Disk Space: {system_info['Used Disk Space']} bytes")
            print(f"Free Disk Space: {system_info['Free Disk Space']} bytes")

        elif choice == "4":
            system_info = get_device_details()
            battery_info = system_info.get("Battery Info", None)
            if battery_info:
                print(f"\nBattery Info: {battery_info}")
            else:
                print(f"\nBattery Percentage: {system_info['Battery Percentage']}%")
                print(f"Power Plugged In: {'Yes' if system_info['Power Plugged In'] else 'No'}")

        elif choice == "5":
            system_info = get_device_details()
            print("\nNetwork Info:")
            for interface, addrs in system_info['Network Info'].items():
                print(f"{interface}:")
                for addr in addrs:
                    print(f"  {addr.family}: {addr.address}")

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("\nInvalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    menu_option_choice()
