---
description: Reduce context by focusing on recent messages without full summarization
---

# Context Pruning

You are being asked to prune the conversation context to reduce token usage. This is a lightweight alternative to full compaction/summarization.

## Arguments Provided

The user may specify pruning parameters:
- `--keep-last N` - Keep only the last N message pairs
- `--from-message ID` - Keep messages from a specific checkpoint ID forward
- `--keep-todos` - Explicitly preserve todo list state (default: true)
- `--keep-file-context` - Preserve recent file reads (default: true)

## Pruning Strategy

Follow these steps:

1. **Identify what to preserve:**
   - Always preserve: Current task description, todo list state, active branch info
   - If `--keep-todos` is set: Preserve all todo-related messages
   - If `--keep-file-context` is set: Preserve the most recent file reads for context
   - If `--from-message ID` is specified: Preserve all messages from that checkpoint forward
   - If `--keep-last N` is specified: Preserve only the last N message pairs

2. **Acknowledge the pruning:**
   Inform the user what context has been pruned and what remains. For example:
   - "Pruned context to last 5 message pairs. Preserved: current task, todos, and recent file reads."
   - "Pruned all context before checkpoint 'feature-design'. Retained 12 messages."

3. **Continue the task:**
   After pruning, continue with the current task using only the retained context.

## Default Behavior

If no specific parameters are provided:
- Keep the last 10 message pairs
- Preserve todo list state
- Preserve the most recent file context (last 3 file reads)
- Preserve git status and branch information

## Important Notes

- This is a **soft prune** - you're focusing on recent context rather than truly deleting old messages
- When files or code are referenced that are no longer in context, you may need to re-read them
- If critical information was pruned, ask the user to provide it again
- After pruning, if you need historical context, inform the user and ask them to use `/context` or provide the specific information needed

## Example Usage

```
/prune --keep-last 5
```
Would instruct you to focus only on the last 5 message pairs while preserving essential state.

```
/prune --from-message checkpoint-1
```
Would instruct you to focus on messages from checkpoint-1 forward.
