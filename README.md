# Peripheral Troubleshooter

A Python desktop GUI application for troubleshooting computer peripherals including printers, monitors, keyboards, and mice.

## Features

- **Device Scanning**: Automatically detects and displays available peripherals
- **Status Monitoring**: Shows device status (online/offline, driver status, battery levels, ink levels)
- **Issue Detection**: Identifies common problems with connected devices
- **Troubleshooting Recommendations**: Provides specific steps to resolve detected issues
- **Report Export**: Generates detailed troubleshooting reports in text format

## Requirements

- Python 3.6 or higher
- tkinter (usually included with Python)

## Installation

1. Clone or download this repository
2. Ensure Python is installed on your system
3. Run the application:

```bash
python peripheral_troubleshooter.py
```

## Usage

1. **Launch the Application**: Run `peripheral_troubleshooter.py`
2. **Scan Devices**: Click "Scan Devices" to detect connected peripherals
3. **Review Results**: Check the status and issues for each device
4. **Follow Recommendations**: Implement suggested troubleshooting steps
5. **Export Report**: Save a detailed report of all findings to a text file

## Mock Data

The application uses sample data to demonstrate functionality. In a real implementation, this would connect to actual system APIs to detect hardware.

## Device Types Supported

- **Printers**: Shows ink/toner levels, connection status, driver status
- **Monitors**: Displays resolution, connection type, driver status
- **Keyboards**: Shows battery level (wireless), connection status
- **Mice**: Shows battery level (wireless), connection status

## Troubleshooting Features

- Driver installation recommendations
- Connection troubleshooting steps
- Low battery/ink warnings
- Device reconnection guidance

## File Structure

- `peripheral_troubleshooter.py`: Main application file containing all classes and GUI
- `requirements.txt`: Python dependencies
- `README.md`: This documentation file
