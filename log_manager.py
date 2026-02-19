import os
import shutil
from datetime import datetime

def manage_logs():
    """
    Check log files and archive them if they're larger than 1 MB.
    This prevents log files from growing forever and consuming too much disk space.
    """
    # Define the maximum size (1 MB = 1,048,576 bytes)
    max_size = 1048576  # 1 MB in bytes

    # List of log files to check
    log_files = [
        "System_Log.md",
        "Logs/watcher_errors.log"
    ]

    # Process each log file
    for log_file in log_files:
        # Check if the file exists before processing
        if os.path.exists(log_file):
            # Get the current size of the file
            file_size = os.path.getsize(log_file)

            # Check if the file is larger than the maximum size
            if file_size > max_size:
                print(f"Log file {log_file} is {file_size} bytes, which is larger than 1 MB. Archiving...")

                # Create a timestamp for the archived file
                timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

                # Create the new filename with the timestamp
                name_parts = log_file.rsplit('.', 1)  # Split at the last dot (extension)
                if len(name_parts) == 2:
                    archived_filename = f"{name_parts[0]}_{timestamp}.{name_parts[1]}"
                else:
                    # If no extension, just append timestamp
                    archived_filename = f"{log_file}_{timestamp}"

                # Move the large log file to the archived name
                shutil.move(log_file, archived_filename)

                # Create a new empty log file with the original name
                # For System_Log.md, we'll add the basic structure
                if log_file == "System_Log.md":
                    with open(log_file, 'w', encoding='utf-8') as new_file:
                        new_file.write("# System Log\n\n## Activity Log\n")

                # For other log files (like watcher_errors.log), create an empty file
                else:
                    # Create the Logs directory if it doesn't exist (for watcher_errors.log)
                    log_dir = os.path.dirname(log_file)
                    if log_dir and not os.path.exists(log_dir):
                        os.makedirs(log_dir)

                    with open(log_file, 'w', encoding='utf-8') as new_file:
                        # Create an empty file for other log types
                        pass

                print(f"Archived {log_file} as {archived_filename}")
                print(f"Created new empty log file: {log_file}")
            else:
                print(f"Log file {log_file} is {file_size} bytes, which is under the 1 MB limit. No action needed.")
        else:
            print(f"Log file {log_file} does not exist. Skipping...")

def main():
    """
    Main function to run the log management process.
    """
    print("Starting log management...")
    manage_logs()
    print("Log management completed.")

if __name__ == "__main__":
    main()