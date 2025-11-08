---
description: Mark a checkpoint in the conversation for later pruning reference
---

# Create Conversation Checkpoint

Create a labeled checkpoint at this point in the conversation that can be referenced later during context pruning.

## Checkpoint Process

1. **Generate checkpoint ID:**
   Create a unique checkpoint identifier based on the label provided or use an auto-incrementing ID (checkpoint-1, checkpoint-2, etc.).

2. **Record checkpoint information:**
   Document the following:
   - Checkpoint ID
   - User-provided label (if any)
   - Current task context
   - Key files in scope
   - Todo list state
   - Approximate message count at this point

3. **Acknowledge the checkpoint:**
   Respond with a clear confirmation message that includes:
   - The checkpoint ID
   - The label (if provided)
   - Brief summary of current state
   - Instructions for how to use it with `/prune`

## Example Response

```
✓ Checkpoint created: checkpoint-feature-design

Summary:
- Task: Implementing user authentication feature
- Files in scope: src/auth/*, tests/auth/*
- Todos: 5 tasks (2 completed, 3 pending)
- Messages: ~25 messages since last checkpoint

To prune context up to this checkpoint later, use:
/prune --from-message checkpoint-feature-design
```

## Default Behavior

If no label is provided, use an auto-incrementing ID (checkpoint-1, checkpoint-2, etc.).

## Important Notes

- Checkpoints are reference points for pruning, not actual snapshots
- When pruning to a checkpoint, all messages before that point are deprioritized
- Checkpoints should be created at logical boundaries (e.g., after completing a major task, before starting a new feature, after resolving an issue)
- Multiple checkpoints can exist; you can prune to any of them

## Recommended Checkpoint Moments

- After completing a major task or feature
- Before starting work on a new, unrelated feature
- After resolving complex bugs or issues
- When context is getting large but current work is complete
- Before switching between different parts of the codebase

## Storage

Checkpoint information is maintained within the conversation context. When the conversation is compacted or the session ends, checkpoint information may be lost unless preserved in files or external storage.

For persistent checkpoints across sessions, consider creating a `.checkpoints` file in your project with checkpoint summaries.
