import os
import time
from datetime import datetime

def log_error(error_message):
    """
    Log error messages to a file with timestamp.
    This prevents the script from crashing when errors occur.
    """
    # Ensure the Logs folder exists
    if not os.path.exists("Logs"):
        os.makedirs("Logs")

    # Create the log entry with timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {error_message}\n"

    # Write the error to the log file
    log_file_path = "Logs/watcher_errors.log"
    try:
        with open(log_file_path, 'a', encoding='utf-8') as log_file:
            log_file.write(log_entry)
    except Exception as e:
        # If we can't write to the log file, at least print to console
        print(f"Could not write to error log: {e}")
        print(f"Original error: {error_message}")

def create_task_file(filename):
    """
    Creates a task file in the Needs_Action folder with the new structured format.
    """
    # Create the task file name using the original filename (without extension) + _task.md
    task_filename = f"{os.path.splitext(filename)[0]}_task.md"
    task_path = os.path.join("Needs_Action", task_filename)

    # Get current timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Create the content for the task file with the new structured format
    content = f"""---
type: file_review
status: pending
priority: medium
created_at: {timestamp}
related_files: ["Inbox/{filename}"]
---

# Review File: {filename}

## Description
A new file '{filename}' was added to the Inbox. Review the content and determine the appropriate action.

## Checklist
- [ ] Review the content of {filename}
- [ ] Determine what action is needed
- [ ] Execute the required action

## Notes
File location: Inbox/{filename}
Detected at: {timestamp}
"""

    # Write the content to the task file
    with open(task_path, 'w', encoding='utf-8') as task_file:
        task_file.write(content)

    print(f"Created task file: {task_filename}")

def main():
    """
    Main function that monitors the Inbox folder for new files.
    Checks every 5 seconds and creates task files for new files.
    Includes error handling to prevent crashes.
    """
    print("Starting file watcher...")
    print("Monitoring Inbox folder for new files...")

    # Ensure necessary folders exist
    # Create Inbox folder if it doesn't exist
    if not os.path.exists("Inbox"):
        print("Inbox folder does not exist. Creating it...")
        os.makedirs("Inbox")

    # Create Needs_Action folder if it doesn't exist
    if not os.path.exists("Needs_Action"):
        print("Needs_Action folder does not exist. Creating it...")
        os.makedirs("Needs_Action")

    # Keep track of files that have already been processed
    processed_files = set()

    # Check what files are already in the Inbox at startup
    try:
        if os.path.exists("Inbox"):
            for filename in os.listdir("Inbox"):
                processed_files.add(filename)
    except Exception as e:
        log_error(f"Error reading Inbox folder at startup: {str(e)}")

    # Wrap the main loop in try/except to prevent crashes
    try:
        while True:
            try:
                # Get current list of files in the Inbox
                if os.path.exists("Inbox"):
                    current_files = set(os.listdir("Inbox"))

                    # Find new files (files that weren't processed before)
                    new_files = current_files - processed_files

                    # Process each new file
                    for new_file in new_files:
                        print(f"New file detected: {new_file}")
                        try:
                            create_task_file(new_file)
                        except Exception as e:
                            log_error(f"Error creating task file for {new_file}: {str(e)}")

                    # Update the set of processed files
                    processed_files = current_files

            except Exception as e:
                log_error(f"Error accessing Inbox folder: {str(e)}")

            # Wait for 5 seconds before checking again
            time.sleep(5)

    except KeyboardInterrupt:
        print("\nFile watcher stopped by user.")

if __name__ == "__main__":
    main()