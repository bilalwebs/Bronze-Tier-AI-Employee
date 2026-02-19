# Bronze Tier AI Employee System

## Overview
The Bronze Tier AI Employee is a locally-running AI assistant system that uses a structured vault system to manage tasks and files. It is designed to be clean, modular, and production-ready while remaining beginner-friendly.

## Features
- **File Monitoring**: Automatically detects new files in the Inbox folder
- **Task Management**: Creates and processes structured task files
- **Workflow Management**: Moves tasks from Needs_Action to Done
- **Logging**: Tracks all activities and errors
- **Planning**: Creates structured plans for pending tasks (Silver Tier ready)
- **Error Handling**: Robust error handling with automatic log rotation
- **Dashboard**: Real-time status tracking

## Prerequisites
This system requires:
- Python 3.6 or higher
- No external dependencies required

## System Structure

### Folders
- **Inbox**: For new files to be processed
- **Needs_Action**: Contains pending task files
- **Done**: Completed task files
- **Logs**: Error and activity logs
- **Plans**: Planning documents and templates

### Core Files
- **Dashboard.md**: Tracks pending and completed tasks
- **Company_Handbook.md**: Operational rules and guidelines
- **System_Log.md**: General system activity log
- **file_watcher.py**: Monitors Inbox and creates task files
- **task_processor.py**: Processes pending tasks
- **log_manager.py**: Manages log file sizes
- **make_plan.py**: Creates planning documents for Silver Tier
- **main.py**: Main controller with command interface
- **Plans/task_template.md**: Template for structured task files

## Installation

1. Clone or download the project to your local machine
2. Ensure Python 3.6+ is installed
3. Navigate to the project directory in terminal/command prompt

## Usage

### Starting the System
Run the main controller to access all system functions:
```bash
python main.py
```

The system will display available commands:
- `watch` - Start monitoring the Inbox folder for new files
- `Process tasks` - Process all pending tasks in Needs_Action folder
- `Make a plan for tasks` - Analyze pending tasks and create a plan
- `quit` - Exit the system

### Complete Workflow

#### 1. File Monitoring
- Start the file watcher with the `watch` command
- Add files to the Inbox folder
- The system automatically creates structured task files in Needs_Action

#### 2. Task Planning (Silver Tier capability)
- Run `Make a plan for tasks` command when you have pending tasks
- The system analyzes all files in Needs_Action and creates a plan
- Plans are saved as Plan_YYYY-MM-DD_HH-MM-SS.md in the Plans folder

#### 3. Task Processing
- Run `Process tasks` command to process all pending tasks
- The system:
  - Reads each task file in Needs_Action
  - Marks tasks as completed
  - Moves files to the Done folder
  - Updates Dashboard.md with completed tasks
  - Logs activities in System_Log.md

#### 4. Log Management
- Run `python log_manager.py` periodically to manage log file sizes
- Files larger than 1 MB are automatically archived with timestamps
- New empty log files are created to continue logging

### Task File Structure
New files in the Inbox create structured task files with:
```yaml
---
type: file_review
status: pending
priority: medium
created_at: <timestamp>
related_files: ["Inbox/<filename>"]
---
```

## File Formats

### Task Template
The system uses the following template for task files:
```
---
type: general_task
status: pending
priority: medium
created_at: <timestamp>
related_files: []
---

# Task Title

## Description
(Explain the task clearly)

## Checklist
- [ ] Step 1
- [ ] Step 2
- [ ] Step 3

## Notes
(Add any reasoning or context here)
```

### Dashboard Structure
Dashboard.md tracks tasks in sections:
- **Pending Tasks**: Currently active tasks
- **Completed Tasks**: Finished tasks
- **System Notes**: Additional information

## Command-Line Usage

### Main Interface
```bash
python main.py
```

### Direct Script Execution
- Monitor files: `python file_watcher.py`
- Process tasks: `python task_processor.py`
- Create plans: `python make_plan.py`
- Manage logs: `python log_manager.py`

## Error Handling
- All errors are logged to `Logs/watcher_errors.log`
- The system includes automatic error handling to prevent crashes
- Large log files are automatically archived by the log manager

## System Rules
The system follows these operational rules:
1. Always log important actions
2. Never take destructive actions without confirmation
3. Move completed tasks to Done
4. Keep task files structured
5. If unsure, ask for clarification

## Directory Structure
```
Bronze_Tier_AI_Employee/
├── Inbox/              # New files to process
├── Needs_Action/       # Pending task files
├── Done/               # Completed task files
├── Logs/               # Error and activity logs
├── Plans/              # Planning documents and templates
│   └── task_template.md
├── Dashboard.md        # Task tracking dashboard
├── Company_Handbook.md # Operational guidelines
├── System_Log.md       # System activity log
├── file_watcher.py     # File monitoring system
├── task_processor.py   # Task processing system
├── log_manager.py      # Log file management
├── make_plan.py        # Planning system (Silver Tier)
└── main.py            # Main controller
```

## Maintenance

### Log Management
Run the log manager periodically to prevent log files from growing too large:
```bash
python log_manager.py
```

### System Monitoring
- Check Dashboard.md for current task status
- Review System_Log.md for activity tracking
- Monitor Logs/ for error information
- Review Plans/ for created planning documents

## Troubleshooting

If the system fails to start:
1. Ensure Python 3.6+ is installed
2. Verify all files are in the correct locations
3. Check that folder permissions allow read/write operations

If tasks are not processing:
1. Verify files exist in Needs_Action folder
2. Check System_Log.md for error messages
3. Review Logs/watcher_errors.log for detailed errors

## Contributing
This system is designed to be modular and extensible. Future enhancements could include:
- Advanced AI processing capabilities
- Integration with external APIs
- Enhanced reporting features
- Web-based interface

## License
This project is designed for educational and personal use.