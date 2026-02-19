import os
import glob
from datetime import datetime

def create_plan():
    """
    Creates a plan file by analyzing all tasks in Needs_Action.
    The plan includes a summary, suggested order, risks, and strategy.
    """
    print("Creating a plan for tasks...")

    # Get current timestamp for the plan filename
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    plan_filename = f"Plans/Plan_{timestamp}.md"

    # Check if Needs_Action folder exists and has files
    if not os.path.exists("Needs_Action"):
        print("Needs_Action folder does not exist.")

        # Create the Plans directory if it doesn't exist
        if not os.path.exists("Plans"):
            os.makedirs("Plans")

        # Create an empty plan file with a message
        with open(plan_filename, 'w', encoding='utf-8') as plan_file:
            plan_file.write(f"# Plan - {timestamp}\n\n")
            plan_file.write("## Summary of Pending Tasks\n")
            plan_file.write("No pending tasks found in Needs_Action folder.\n\n")
            plan_file.write("## Suggested Order of Execution\n")
            plan_file.write("No tasks to execute.\n\n")
            plan_file.write("## Risks or Unclear Items\n")
            plan_file.write("No risks identified as no tasks are pending.\n\n")
            plan_file.write("## Strategy\n")
            plan_file.write("No strategy needed as there are no pending tasks.\n")

        print(f"Created plan file: {plan_filename}")
        return

    # Get all task files in Needs_Action
    task_files = glob.glob("Needs_Action/*.md")

    if not task_files:
        print("No task files found in Needs_Action folder.")

        # Create the Plans directory if it doesn't exist
        if not os.path.exists("Plans"):
            os.makedirs("Plans")

        # Create an empty plan file with a message
        with open(plan_filename, 'w', encoding='utf-8') as plan_file:
            plan_file.write(f"# Plan - {timestamp}\n\n")
            plan_file.write("## Summary of Pending Tasks\n")
            plan_file.write("No pending tasks found in Needs_Action folder.\n\n")
            plan_file.write("## Suggested Order of Execution\n")
            plan_file.write("No tasks to execute.\n\n")
            plan_file.write("## Risks or Unclear Items\n")
            plan_file.write("No risks identified as no tasks are pending.\n\n")
            plan_file.write("## Strategy\n")
            plan_file.write("No strategy needed as there are no pending tasks.\n")

        print(f"Created plan file: {plan_filename}")
        return

    # Read and analyze each task file
    tasks = []
    for task_file in task_files:
        try:
            with open(task_file, 'r', encoding='utf-8') as f:
                content = f.read()
                tasks.append({
                    'filename': os.path.basename(task_file),
                    'content': content
                })
        except Exception as e:
            print(f"Error reading {task_file}: {str(e)}")

    # Analyze task types and create summary
    task_types = {}
    for task in tasks:
        # Try to extract the task type from the YAML frontmatter
        lines = task['content'].split('\n')
        task_type = "unknown"
        for line in lines:
            if line.strip().startswith('type:'):
                task_type = line.split(':', 1)[1].strip()
                break

        if task_type not in task_types:
            task_types[task_type] = []
        task_types[task_type].append(task['filename'])

    # Create summary
    summary = f"Found {len(tasks)} pending task(s) in Needs_Action folder:\n\n"
    for task_type, task_list in task_types.items():
        summary += f"- {task_type.title()}: {len(task_list)} task(s) - {', '.join(task_list)}\n"

    # Determine suggested order based on priority if available
    # If no priority is specified, just list them in the order found
    suggested_order = "Based on task types and potential complexity:\n\n"
    for i, task in enumerate(tasks, 1):
        # Try to extract priority from the YAML frontmatter
        priority = "unknown"
        lines = task['content'].split('\n')
        for line in lines:
            if line.strip().startswith('priority:'):
                priority = line.split(':', 1)[1].strip()
                break

        suggested_order += f"{i}. Process {task['filename']} (Priority: {priority})\n"

    # Identify risks or unclear items
    risks = []
    for task in tasks:
        # Look for incomplete checklists or unclear instructions
        if '[ ]' in task['content'] and '[x]' not in task['content'].replace('[ ]', ''):
            risks.append(f"- {task['filename']} has incomplete checklist items")

        # Look for any placeholder text that might indicate unclear requirements
        if '(Explain the task clearly)' in task['content']:
            risks.append(f"- {task['filename']} has placeholder description not filled in")

        if '(Add any reasoning or context here)' in task['content']:
            risks.append(f"- {task['filename']} has placeholder notes not filled in")

    if not risks:
        risks = ["- No specific risks identified"]

    # Create strategy
    strategy = (
        "This plan prioritizes tasks based on their type and complexity. "
        "General approach:\n"
        "1. Review each task file carefully to understand requirements\n"
        "2. Complete checklist items in sequence\n"
        "3. Update task status as completed after finishing\n"
        "4. Move completed tasks to the Done folder\n"
        "5. Document any issues or dependencies in System_Log.md"
    )

    # Create the plan file in the Plans folder
    # Ensure Plans folder exists
    if not os.path.exists("Plans"):
        os.makedirs("Plans")

    with open(plan_filename, 'w', encoding='utf-8') as plan_file:
        plan_file.write(f"# Plan - {timestamp}\n\n")
        plan_file.write("## Summary of Pending Tasks\n")
        plan_file.write(summary + "\n")
        plan_file.write("## Suggested Order of Execution\n")
        plan_file.write(suggested_order + "\n")
        plan_file.write("## Risks or Unclear Items\n")
        for risk in risks:
            plan_file.write(f"- {risk}\n")
        plan_file.write("\n")
        plan_file.write("## Strategy\n")
        plan_file.write(strategy + "\n")

    print(f"Created plan file: {plan_filename}")
    print(f"Plan includes {len(tasks)} task(s) and analysis.")

def main():
    """
    Main function to run the plan creation process.
    This function is called when the script is run directly.
    """
    create_plan()

if __name__ == "__main__":
    main()