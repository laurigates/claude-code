# Context Pruning Plugin - Usage Examples

This document provides real-world scenarios and examples for using the Context Pruning plugin effectively.

## Scenario 1: Multi-Feature Development Session

**Context:** You're working on a large project and have already implemented several features in one session. The conversation is getting long and you want to focus on the current feature without losing focus.

### Workflow

```bash
# Start working on Feature A
User: Let's implement the user profile feature

[...many messages of implementation...]

# Mark completion and create checkpoint
User: /checkpoint "User profile feature complete"
Claude: ✓ Checkpoint created: checkpoint-user-profile
        Summary: Completed user profile feature
        [details...]

# Start Feature B
User: Now let's work on the notifications system

[...many more messages...]

# Context is getting long, prune to just the notifications work
User: /prune --from-message checkpoint-user-profile
Claude: Pruned all context before checkpoint 'checkpoint-user-profile'.
        Retained 25 messages related to notifications system.

# Continue with focused context
User: Let's add email notifications
```

### Benefits
- ✅ Maintains focus on current feature
- ✅ Preserves important state (todos, file context)
- ✅ Faster than full compaction
- ✅ Can reference checkpoint if needed later

## Scenario 2: Debugging Session

**Context:** You're debugging a complex issue and have gone down several rabbit holes. You want to reset and focus on the core problem.

### Workflow

```bash
# Initial investigation
User: There's a bug where users can't log in

[...extensive investigation of authentication code...]
[...checking database connections...]
[...reviewing session management...]
[...30+ messages later...]

# Create checkpoint before narrowing focus
User: /checkpoint "Initial investigation complete"

# After finding the root cause
User: I found it - the issue is in the session timeout logic

# Prune to just recent relevant messages
User: /prune --keep-last 8
Claude: Pruned context to last 8 message pairs.
        Preserved: current task (session timeout fix), todos, recent file reads.

# Focus on the fix with clean context
User: Let's fix the session timeout bug
```

### Benefits
- ✅ Removes investigative "noise"
- ✅ Keeps focus on actual solution
- ✅ Checkpoint preserves investigation trail if needed
- ✅ Cleaner context for code review later

## Scenario 3: Code Review Preparation

**Context:** Before creating a PR, you want to review your changes with Claude but the conversation has a lot of experimentation and false starts.

### Workflow

```bash
# Long development session with experiments
User: Let's try approach A for handling errors

[...implementation and testing...]

User: That didn't work, let's try approach B

[...more implementation...]

User: Actually, let's go with approach C

[...final implementation...]

# Before code review, prune to just the final implementation
User: /checkpoint "Final implementation before review"
User: /prune --keep-last 10 --keep-file-context

Claude: Pruned to last 10 message pairs.
        Preserved: Final implementation files, todos, git status.

# Clean slate for code review
User: Now review the code for any issues
```

### Benefits
- ✅ Code review focuses on final code, not experiments
- ✅ Cleaner review feedback
- ✅ Faster review without irrelevant context
- ✅ Can still reference full history if needed

## Scenario 4: Context Management During Long Pairing Session

**Context:** You're pair programming with Claude for several hours across multiple tasks. You want to periodically clean up context.

### Workflow

```bash
# Task 1: Authentication
User: Implement JWT authentication

[...implementation...]

User: /checkpoint "Auth implementation done"

# Task 2: API Endpoints
User: Now create the user API endpoints

[...implementation...]

User: /checkpoint "API endpoints complete"

# Task 3: Frontend Integration
User: Let's integrate the frontend

[...implementation...]

# Periodic pruning hint appears from PreCompact hook
Claude: ╭─ Context Management Tip ───────────────────────╮
        │ Your conversation is getting long. Consider:   │
        │ • /prune --keep-last 10                        │
        │ • /prune --from-message checkpoint-ID          │
        │ • /checkpoint "label"                          │
        ╰────────────────────────────────────────────────╯

# Prune to just the frontend work
User: /prune --from-message checkpoint-api-endpoints

# Continue with focused context
User: Add error handling to the frontend forms
```

### Benefits
- ✅ Maintains manageable context throughout long session
- ✅ Checkpoints provide clear task boundaries
- ✅ Can prune to any checkpoint as needed
- ✅ Proactive hints prevent context overflow

## Scenario 5: Teaching and Exploration Session

**Context:** You're learning a new codebase and asking Claude many exploratory questions. You want to transition from exploration to implementation.

### Workflow

```bash
# Exploration phase
User: Explain how the authentication system works

[...explanation...]

User: How does the database layer work?

[...explanation...]

User: What's the testing strategy?

[...explanation...]

[...20+ questions later...]

# Ready to implement
User: /checkpoint "Exploration complete"
User: /prune --keep-last 5

Claude: Pruned to last 5 message pairs.
        You now have clean context for implementation.
        Key learnings from exploration preserved in checkpoint.

# Clean slate for implementation
User: Now let's implement the new feature using what we learned
```

### Benefits
- ✅ Separates learning from doing
- ✅ Implementation has focused context
- ✅ Can reference exploration checkpoint if needed
- ✅ Cleaner mental model for implementation

## Scenario 6: Emergency Bug Fix in Long Session

**Context:** You're in the middle of feature development when an urgent bug needs fixing. After the fix, you want to return to the feature work.

### Workflow

```bash
# Working on Feature X
User: Implementing the new dashboard feature

[...extensive feature development...]

# Emergency bug report
User: /checkpoint "Dashboard work before bug fix"

User: Emergency: Production bug in payment processing!

[...bug investigation and fix...]

User: Bug fixed and deployed

# Return to feature work
User: /prune --from-message checkpoint-dashboard-work
Claude: Pruned to checkpoint 'checkpoint-dashboard-work'.
        Restored context to dashboard feature development.
        Removed bug fix noise from context.

# Continue feature work with clean context
User: Now back to the dashboard - let's add the analytics widget
```

### Benefits
- ✅ Emergency fix doesn't pollute feature context
- ✅ Easy context switching with checkpoints
- ✅ Can focus on one thing at a time
- ✅ Clean return to original work

## Best Practices

### When to Create Checkpoints

✅ **Good times to checkpoint:**
- After completing a major task or feature
- Before starting a new, unrelated task
- Before investigating a bug (separate investigation from implementation)
- Before code review or refactoring
- At the end of a work session (for multi-day projects)

❌ **Avoid checkpointing:**
- In the middle of a task
- Too frequently (every few messages)
- Before you have anything meaningful to preserve

### When to Prune

✅ **Good times to prune:**
- When context grows beyond ~50 messages
- When switching focus between features
- Before code review or testing phases
- After exploratory investigation is complete
- When the conversation has many false starts

❌ **Avoid pruning:**
- When you still need historical context
- Too aggressively (losing important information)
- Without creating checkpoints first
- In the middle of complex, interconnected tasks

### Pruning Strategies

**Conservative Pruning (--keep-last 15+)**
- Use when: Recently touched code might need reference
- Preserves: More context, safer approach
- Trade-off: Less aggressive token reduction

**Aggressive Pruning (--keep-last 5)**
- Use when: Clear task boundary, don't need history
- Preserves: Only immediate context
- Trade-off: May need to re-read files

**Checkpoint-Based Pruning (--from-message)**
- Use when: Clear task boundaries with checkpoints
- Preserves: Everything from specific point forward
- Trade-off: Requires checkpoint discipline

## Combining with Other Features

### With `/compact`

```bash
# First, prune to focus context
/prune --keep-last 10

# Then let automatic compaction happen
# or trigger manually
/compact
```

### With `/context`

```bash
# Check token usage
/context

# If high, prune before compaction
/prune --keep-last 12

# Check again
/context
```

### With Todo Lists

```bash
# Pruning always preserves todos by default
/prune --keep-last 5 --keep-todos

# Verify todos are intact
[check that todos are still present]
```

## Tips and Tricks

1. **Create checkpoints liberally** - They're cheap and useful
2. **Use descriptive labels** - Makes pruning decisions easier later
3. **Check `/context` before pruning** - Understand what you're working with
4. **Start conservative** - Use `--keep-last 15` before trying aggressive pruning
5. **Combine with compaction** - Prune for speed, compact for token reduction
6. **Document checkpoints** - Consider keeping a `.checkpoints` file for reference

## Anti-Patterns

❌ **Over-pruning**
```bash
# Every few messages
/prune --keep-last 2  # Too aggressive!
```

✅ **Better:**
```bash
# When context actually needs reduction
/prune --keep-last 10  # Reasonable default
```

---

❌ **No checkpoint strategy**
```bash
# Random pruning without references
/prune --keep-last 5  # Where are we? What did we lose?
```

✅ **Better:**
```bash
/checkpoint "Before pruning"
/prune --keep-last 5  # Can reference checkpoint if needed
```

---

❌ **Pruning mid-task**
```bash
# In the middle of implementing a feature
/prune --keep-last 3  # Lost important context!
```

✅ **Better:**
```bash
# Wait until task is complete or at a logical boundary
/checkpoint "Feature X complete"
/prune --from-message checkpoint-feature-x
```

## Measuring Success

Good indicators that pruning is working well:

- ✅ Conversation stays focused on current task
- ✅ Claude doesn't reference irrelevant old context
- ✅ Fewer automatic compaction events
- ✅ Faster response times (less context to process)
- ✅ Clear task boundaries with checkpoints

Signs you need to adjust your strategy:

- ⚠️ Claude asks for files you recently discussed
- ⚠️ Lost track of important decisions or context
- ⚠️ Pruning too frequently (more than every 20-30 messages)
- ⚠️ Not using checkpoints effectively

## Advanced Usage

### Persistent Checkpoints

Create a `.checkpoints` file in your project:

```bash
# After creating important checkpoints
User: Save our checkpoints to .checkpoints file

Claude: [creates/updates .checkpoints with checkpoint summaries]
```

### Custom Pruning Strategies

```bash
# Domain-specific pruning
/prune --keep-last 10 --keep-todos --keep-file-context

# Combine with explicit instructions
Remember: focus only on the authentication module.
Ignore all previous discussions about the payment system.
```

### Session Planning

```bash
# At start of session
User: /checkpoint "Session start - Auth refactoring"

# During session
User: /checkpoint "Phase 1 complete"
User: /checkpoint "Phase 2 complete"

# End of session
User: /checkpoint "Session end"
```

This creates a clear session structure that can be referenced later or in future sessions.