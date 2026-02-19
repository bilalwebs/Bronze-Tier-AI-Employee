import os
import sys
from file_watcher import main as file_watcher_main
from task_processor import process_tasks
from make_plan import create_plan

def main():
    """
    Main controller for the Bronze Tier AI Employee.
    Listens for commands and executes the appropriate behavior.
    """
    print("Bronze Tier AI Employee System")
    print("Commands available:")
    print("  'watch' - Start monitoring Inbox folder for new files")
    print("  'Process tasks' - Process all pending tasks in Needs_Action folder")
    print("  'Make a plan for tasks' - Analyze pending tasks and create a plan")
    print("  'quit' - Exit the system")

    while True:
        command = input("\nEnter command: ").strip()

        if command.lower() == "watch":
            print("Starting file watcher...")
            file_watcher_main()
        elif command.lower() == "process tasks":
            print("Processing tasks...")
            process_tasks()
        elif command.lower() == "make a plan for tasks":
            print("Making a plan for tasks...")
            create_plan()
        elif command.lower() in ["quit", "exit"]:
            print("Shutting down system...")
            break
        else:
            print(f"Unknown command: {command}")
            print("Available commands: 'watch', 'Process tasks', 'Make a plan for tasks', 'quit'")

if __name__ == "__main__":
    main()