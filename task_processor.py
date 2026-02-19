import os
import shutil
import re
from datetime import datetime

def process_tasks():
    """
    Process tasks by reading task files in Needs_Action, marking them as completed,
    moving them to Done, updating Dashboard, and logging activity.
    """
    print("Starting task processing...")

    # Check if Needs_Action folder exists
    if not os.path.exists("Needs_Action"):
        print("Needs_Action folder does not exist. Nothing to process.")
        return

    # Get all task files in Needs_Action folder
    task_files = [f for f in os.listdir("Needs_Action") if f.endswith('.md')]

    if not task_files:
        print("No task files found in Needs_Action folder.")
        return

    print(f"Found {len(task_files)} task files to process.")

    for task_file in task_files:
        process_single_task(task_file)

def process_single_task(task_file):
    """
    Process a single task file: mark as completed, move to Done, update Dashboard, log activity.
    """
    task_path = os.path.join("Needs_Action", task_file)

    # Read the task file content
    with open(task_path, 'r', encoding='utf-8') as file:
        content = file.read()

    # Extract the filename from the task metadata
    filename_match = re.search(r'filename: (.+)', content)
    if filename_match:
        original_filename = filename_match.group(1)
    else:
        original_filename = task_file.replace('_task.md', '')

    # Mark the status as completed in the content
    updated_content = re.sub(r'(status: )\w+', r'\g<1>completed', content)

    # Update the content with completion timestamp
    completion_timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if "---" in updated_content:  # If using YAML frontmatter
        # Find the position after the second ---
        parts = updated_content.split("---", 2)
        if len(parts) >= 3:
            updated_content = f"{parts[0]}---\n{parts[1]}completed_at: {completion_timestamp}\n---{parts[2]}"

    # Write the updated content back to the file
    with open(task_path, 'w', encoding='utf-8') as file:
        file.write(updated_content)

    print(f"Marked task as completed: {task_file}")

    # Move the file to the Done folder
    if not os.path.exists("Done"):
        os.makedirs("Done")

    done_path = os.path.join("Done", task_file)
    shutil.move(task_path, done_path)

    print(f"Moved task to Done folder: {task_file}")

    # Update Dashboard.md
    update_dashboard(original_filename)

    # Update System_Log.md
    update_system_log(original_filename)

def update_dashboard(filename):
    """
    Update Dashboard.md by adding the task to Completed Tasks and removing from Pending Tasks.
    """
    dashboard_path = "Dashboard.md"

    if not os.path.exists(dashboard_path):
        print(f"{dashboard_path} not found. Creating a new one.")
        with open(dashboard_path, 'w', encoding='utf-8') as file:
            file.write("# AI Employee Dashboard\n\n## Pending Tasks\n- [ ]\n\n## Completed Tasks\n- [ ]\n\n## System Notes\n- ")

    with open(dashboard_path, 'r', encoding='utf-8') as file:
        content = file.read()

    # Add the task to Completed Tasks section
    completed_section_start = content.find("## Completed Tasks")
    if completed_section_start != -1:
        # Find the end of the Completed Tasks section (next section or end of file)
        next_section_start = content.find("## ", completed_section_start + 15)
        if next_section_start == -1:  # If no next section, use end of file
            next_section_start = len(content)

        completed_section = content[completed_section_start:next_section_start]

        # Add the completed task to the list if not already present
        if f"- [ ] {filename}" not in completed_section and f"- [x] {filename}" not in completed_section:
            # Find the list items in the section
            lines = completed_section.split('\n')
            for i, line in enumerate(lines):
                if line.strip().startswith('- ['):
                    # Insert the completed task after the last list item
                    lines.insert(i, f"- [x] {filename} - Completed at {datetime.now().strftime('%Y-%m-%d %H:%M')}")
                    break
            else:
                # If no list items found, add directly after the section header
                lines.insert(1, f"- [x] {filename} - Completed at {datetime.now().strftime('%Y-%m-%d %H:%M')}")

            # Reconstruct the content
            new_completed_section = '\n'.join(lines)
            content = content[:completed_section_start] + new_completed_section + content[next_section_start:]

    # Remove the task from Pending Tasks section
    pending_section_start = content.find("## Pending Tasks")
    if pending_section_start != -1:
        # Find the end of the Pending Tasks section
        next_section_start = content.find("## ", pending_section_start + 15)
        if next_section_start == -1:  # If no next section after Pending Tasks, find Completed Tasks
            next_section_start = content.find("## Completed Tasks")
            if next_section_start == -1:  # If no Completed Tasks section, use end of file
                next_section_start = len(content)
            else:
                next_section_start = next_section_start
        if next_section_start == -1:
            next_section_start = len(content)

        pending_section = content[pending_section_start:next_section_start]

        # Remove the task from pending list if present
        lines = pending_section.split('\n')
        updated_lines = []
        for line in lines:
            if f"- [ ] {filename}" not in line:
                updated_lines.append(line)

        # Reconstruct the content
        new_pending_section = '\n'.join(updated_lines)
        content = content[:pending_section_start] + new_pending_section + content[next_section_start:]

    # Write the updated content back to Dashboard.md
    with open(dashboard_path, 'w', encoding='utf-8') as file:
        file.write(content)

    print(f"Updated Dashboard.md for task: {filename}")

def update_system_log(filename):
    """
    Append a short entry to System_Log.md describing what was completed.
    """
    log_path = "System_Log.md"

    if not os.path.exists(log_path):
        print(f"{log_path} not found. Creating a new one.")
        with open(log_path, 'w', encoding='utf-8') as file:
            file.write("# System Log\n\n## Activity Log\n")

    # Read the current log
    with open(log_path, 'r', encoding='utf-8') as file:
        content = file.read()

    # Add the new log entry before any existing entries but after the Activity Log header
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    new_entry = f"- [{timestamp}] Completed task for file: {filename}\n"

    # Insert the new entry after the "## Activity Log" line
    lines = content.split('\n')
    for i, line in enumerate(lines):
        if line.strip() == "## Activity Log":
            lines.insert(i + 1, new_entry)
            break
    else:
        # If Activity Log header not found, add it with the entry
        lines.append("## Activity Log")
        lines.append(new_entry)

    updated_content = '\n'.join(lines)

    # Write the updated content back to System_Log.md
    with open(log_path, 'w', encoding='utf-8') as file:
        file.write(updated_content)

    print(f"Updated System_Log.md for task: {filename}")

if __name__ == "__main__":
    process_tasks()