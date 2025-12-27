<div style="text-align: center;">

# Device Infoga
</div>
<div style="text-align: center;">
  <img src="assets/logo.jpg" alt="Logo" width="100" />
</div>


This project collects and displays various system and device details, including:
- **OS information**
- **Memory and CPU usage**
- **Disk usage**
- **Battery status** (if available)
- **Network details**

The goal of this project is to provide an easy way to get detailed information about your system, either via a command-line interface (CLI) or a graphical user interface (GUI) built using Tkinter.

## Features

- Collects detailed system information using the `psutil` library.
- Provides both a **CLI** and a **GUI** interface for easy access.
- Displays real-time statistics on system health (memory, CPU, disk usage).
- Battery status is shown if the device is portable.
- Network details such as IP address and network interfaces are displayed.

## Requirements

- **Python 3.x**: Make sure Python 3 is installed on your system.
- **psutil**: A cross-platform library used for retrieving system and device information.
- **tkinter**: A built-in Python library for creating graphical user interfaces (GUI).

You can install the required dependencies by running:

```bash
pip install -r requirements.txt
```

## Project Structure

The project is organized as follows:

```plaintext
device_info_project/
│
├── assets/                # Folder for images, icons, or other resources (optional)
│   └── icon.jpg           # Example: Project icons or images (if needed)
│
├── docs/                  # Documentation folder (optional)
│   └── setup_guide.md     # Example: Setup and configuration guides
│
├── src/                   # Folder for source code
│   ├── __init__.py        # Marks the directory as a Python package (optional)
│   ├── cli.py             # Command-line interface version of the program
│   ├── gui.py             # Tkinter GUI version of the program
│   ├── system_info.py     # Code to collect system and device details (reusable)
│   ├── utils.py           # Utility functions for reusable tasks
│   └── requirements.txt   # Dependencies for the project
│
├── tests/                 # Folder for unit tests or integration tests
│   ├── test_system_info.py # Test cases for system_info.py
│   └── test_gui.py        # Test cases for gui.py
│
├── .gitignore             # Git ignore file
├── README.md              # Project description, setup instructions, etc.
└── requirements.txt       # Main dependencies for the project
```

### Important Files

* **`cli.py`**: Command-line version of the program that displays system info in the terminal.
* **`gui.py`**: Tkinter GUI version of the program for users who prefer a graphical interface.
* **`system_info.py`**: Contains the logic for gathering system and device information (CPU, memory, etc.).
* **`utils.py`**: Holds utility functions that are shared between the different parts of the code.
* **`requirements.txt`**: Lists all the dependencies required for the project.

## Installation

1. **Clone the repository** or **download** the project.

   ```bash
   git clone https://github.com/Javrioth/device_info_project.git
   ```
2. **Install dependencies** by running:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Command-Line Interface (CLI)

To run the command-line interface version of the program, navigate to the `src` folder and run the following command:

```bash
python cli.py
```

### Graphical User Interface (GUI)

To run the Tkinter GUI version of the program, navigate to the `src` folder and execute:

```bash
python gui.py
```

This will launch a graphical window displaying the system information.

## Running Tests

You can run unit tests to ensure that everything is working correctly. The tests are located in the `tests` folder.

To run the tests, you can use the `pytest` testing framework:

```bash
pytest
```

