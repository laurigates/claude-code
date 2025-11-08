# Context Pruning Plugin

A lightweight context management plugin for Claude Code that provides an alternative to full compaction/summarization. This plugin implements the feature requested in [issue #6390](https://github.com/anthropics/claude-code/issues/6390).

## Overview

When conversations grow long, Claude Code automatically compacts the conversation history through summarization. While effective, this process:
- Takes time to process and summarize
- May lose some details in compression
- Costs tokens for the summarization step

The Context Pruning plugin provides a **faster, more predictable alternative** by allowing you to:
- Keep only recent messages
- Mark and preserve specific conversation checkpoints
- Manually control what context to retain
- Get automatic hints when context grows large

## Features

### Commands

#### `/prune` - Lightweight Context Reduction

Reduce conversation context without full summarization. Supports multiple strategies:

**Basic usage:**
```bash
/prune                          # Default: keep last 10 message pairs
/prune --keep-last 5            # Keep only the last 5 message pairs
/prune --from-message ID        # Keep messages from a checkpoint forward
```

**Advanced options:**
```bash
/prune --keep-last 10 --keep-todos          # Preserve todo list state
/prune --keep-last 8 --keep-file-context    # Preserve recent file reads
```

#### `/checkpoint` - Mark Conversation Waypoints

Create labeled checkpoints that can be used as pruning reference points:

```bash
/checkpoint "Feature design completed"
/checkpoint "Bug fix phase"
/checkpoint                     # Auto-generates checkpoint-1, checkpoint-2, etc.
```

### Hooks

#### PreCompact Hook

Runs before automatic compaction and provides context management hints:
- Suggests using `/prune` when context grows large
- Tracks compaction frequency per session
- Non-intrusive: appears every 3rd compaction

#### SessionStart Hook

Informs Claude about available context management commands at the start of each session.

## Installation

### Option 1: Clone this repository

If you've cloned the claude-code repository:

```bash
# The plugin is already available in plugins/context-pruning/
# Enable it in your project's .claude/settings.json
```

### Option 2: Copy to your project

Copy the plugin directory to your project:

```bash
cp -r /path/to/claude-code/plugins/context-pruning ~/.claude/plugins/
```

### Option 3: Install via plugin manager

```bash
# In Claude Code
/plugin install context-pruning
```

## Configuration

### Environment Variables

Configure the plugin behavior via environment variables:

```bash
# Disable pruning hints in PreCompact hook
export ENABLE_PRUNING_HINTS=0

# Change minimum messages before showing hints (default: 20)
export MIN_MESSAGES_FOR_PRUNING_HINT=30
```

### In .claude/settings.json

```json
{
  "plugins": {
    "context-pruning": {
      "enabled": true
    }
  }
}
```

## Usage Examples

### Example 1: Basic Pruning

```
User: The conversation is getting too long. Let's clean it up.
User: /prune --keep-last 5

Claude: Pruned context to last 5 message pairs. Preserved: current task, todos, and recent file reads.
```

### Example 2: Checkpoint-Based Workflow

```
User: I've finished the authentication feature design.
User: /checkpoint "Auth design completed"

Claude: ✓ Checkpoint created: checkpoint-auth-design
        Summary: Completed authentication feature design
        Messages: ~30 messages at this checkpoint

        To prune to this checkpoint later, use:
        /prune --from-message checkpoint-auth-design

[...many messages later...]

User: Let's focus on just the authentication work.
User: /prune --from-message checkpoint-auth-design

Claude: Pruned all context before checkpoint 'checkpoint-auth-design'.
        Retained 15 messages related to authentication feature.
```

### Example 3: Strategic Pruning During Long Sessions

```
User: We've been working on multiple features. Let's prune old context.
User: /checkpoint "Pre-testing phase"
User: /prune --keep-last 15 --keep-todos

Claude: ✓ Checkpoint created: checkpoint-pre-testing
        Pruned to last 15 message pairs while preserving:
        - All todo list updates
        - Recent file reads (last 3 files)
        - Git branch information
```

## How It Works

### Soft Pruning

This plugin implements "soft pruning" rather than true message deletion:

1. **Commands instruct Claude** on what context to focus on
2. **Claude prioritizes recent messages** and ignores older context
3. **Essential state is preserved** (todos, file context, git info)
4. **No actual deletion** from conversation history occurs

This approach:
- ✅ Works within the plugin system constraints
- ✅ Is fast (no summarization processing)
- ✅ Is predictable (you control what's retained)
- ✅ Preserves details (no compression artifacts)
- ⚠️ Doesn't reduce actual token count until next compaction
- ⚠️ Requires Claude to follow instructions to ignore old context

### Relationship to Compaction

Context pruning **complements** rather than replaces compaction:

| Feature | Context Pruning | Compaction |
|---------|----------------|------------|
| Speed | Fast (instant) | Slower (requires processing) |
| Detail Preservation | High | Medium (summarization may lose details) |
| Token Reduction | Delayed (until compaction) | Immediate |
| User Control | High (explicit commands) | Low (automatic) |
| Best For | Quick context reset | Long-term token management |

**Recommended workflow:**
1. Use `/prune` for quick context resets during active development
2. Let automatic compaction handle long-term token management
3. Use `/checkpoint` before major transitions to enable easy pruning later

## Benefits

Based on the original feature request ([issue #6390](https://github.com/anthropics/claude-code/issues/6390)):

- **⚡ Faster execution**: No summarization processing delays
- **🎯 Predictability**: Explicit control over retained content
- **💰 Cost efficiency**: No token usage on summarization steps
- **📋 Content preservation**: No information loss through compression
- **🔄 Flexible workflows**: Multiple pruning strategies for different scenarios

## Limitations

### Technical Constraints

1. **No true deletion**: Messages remain in conversation history until compaction
2. **Token count**: Doesn't immediately reduce token usage (happens at next compaction)
3. **Relies on instruction following**: Claude must follow pruning instructions
4. **Session-scoped**: Checkpoints don't persist across different Claude Code sessions

### Implementation Notes

This plugin works within the constraints of the Claude Code plugin system:
- Custom commands provide instructions to Claude
- Hooks add context and suggestions
- True message deletion would require core CLI changes

For true message deletion and immediate token reduction, this feature would need to be implemented in the core Claude Code CLI. This plugin provides the best approximation possible using the available plugin APIs.

## Future Enhancements

Potential improvements if core CLI support is added:

- **True message deletion** from conversation history
- **Immediate token count reduction** after pruning
- **Persistent checkpoints** across sessions
- **Visual indicators** showing pruned regions
- **Undo/restore** pruned context
- **Auto-pruning strategies** based on conversation patterns

## Troubleshooting

### Pruning doesn't seem to reduce token count

This is expected. Soft pruning instructs Claude to ignore old context but doesn't delete messages. Token reduction happens at the next automatic compaction.

### Claude still references old context after pruning

Try being more explicit:
```
/prune --keep-last 5
Remember: focus only on the last 5 message pairs. Ignore all earlier context.
```

### Checkpoints not persisting across sessions

Checkpoints are stored in conversation context and are lost when the session ends. For persistent checkpoints, create a `.checkpoints` file in your project with summaries.

### Hook messages not appearing

Check that hooks are enabled:
```bash
echo $ENABLE_PRUNING_HINTS  # Should be 1 (default) or unset
```

## Related Issues

- [#6390](https://github.com/anthropics/claude-code/issues/6390) - Original feature request
- [#7359](https://github.com/anthropics/claude-code/issues/7359) - Related compaction discussion
- [#7821](https://github.com/anthropics/claude-code/issues/7821) - Context management improvements
- [#7919](https://github.com/anthropics/claude-code/issues/7919) - Compaction options
- [#10281](https://github.com/anthropics/claude-code/issues/10281) - Partial implementation

## Contributing

Contributions are welcome! Areas for improvement:

- Additional pruning strategies
- Better checkpoint management
- Integration with persistent storage
- Performance optimizations
- Documentation improvements

## License

This plugin is part of the Claude Code project and follows the same license terms. See [LICENSE.md](../../LICENSE.md) for details.

## Support

- **Documentation**: [Claude Code Plugins](https://docs.anthropic.com/en/docs/claude-code/plugins)
- **Issues**: [GitHub Issues](https://github.com/anthropics/claude-code/issues)
- **Discord**: [Claude Developers Discord](https://anthropic.com/discord)