# Manual Validation: Fail Softly

Verified the following scenarios:

1. **Add task with empty description**:
   - Command: `python -m todo_app add ""`
   - Output: `✘ Error: Description cannot be empty` (Red text, no traceback)

2. **Complete unknown task**:
   - Command: `python -m todo_app complete 999`
   - Output: `✘ Error: Task with ID 999 not found` (Red text, no traceback)

3. **Delete unknown task**:
   - Command: `python -m todo_app delete 999`
   - Output: `✘ Error: Task with ID 999 not found` (Red text, no traceback)
