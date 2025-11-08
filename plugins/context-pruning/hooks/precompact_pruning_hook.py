#!/usr/bin/env python3
"""
Context Pruning Hook for Claude Code
This PreCompact hook runs before automatic compaction and provides
guidance on context management strategy.
"""

import json
import os
import sys
from datetime import datetime

# Configuration
ENABLE_PRUNING_HINTS = os.environ.get("ENABLE_PRUNING_HINTS", "1")
MIN_MESSAGES_FOR_HINT = int(os.environ.get("MIN_MESSAGES_FOR_PRUNING_HINT", "20"))

def get_state_file(session_id):
    """Get session-specific state file path."""
    return os.path.expanduser(f"~/.claude/context_pruning_state_{session_id}.json")

def load_state(session_id):
    """Load the state from file."""
    state_file = get_state_file(session_id)
    if os.path.exists(state_file):
        try:
            with open(state_file, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}
    return {}

def save_state(session_id, state):
    """Save the state to file."""
    state_file = get_state_file(session_id)
    try:
        os.makedirs(os.path.dirname(state_file), exist_ok=True)
        with open(state_file, "w") as f:
            json.dump(state, f)
    except IOError:
        pass  # Fail silently if we can't save state

def main():
    """Main hook function."""
    # Check if pruning hints are enabled
    if ENABLE_PRUNING_HINTS == "0":
        sys.exit(0)

    # Read input from stdin
    try:
        input_data = json.loads(sys.stdin.read())
    except json.JSONDecodeError:
        sys.exit(0)  # Allow compaction to proceed if we can't parse input

    session_id = input_data.get("session_id", "default")

    # Load state
    state = load_state(session_id)

    # Track compaction count
    compaction_count = state.get("compaction_count", 0)
    last_pruning_suggestion = state.get("last_pruning_suggestion", 0)

    # Increment compaction count
    compaction_count += 1

    # Provide pruning hint every 3rd compaction if user hasn't used /prune recently
    should_suggest = (compaction_count % 3 == 0) and (compaction_count > last_pruning_suggestion)

    if should_suggest:
        hint_message = """
╭─ Context Management Tip ────────────────────────────────────────╮
│                                                                  │
│  Your conversation is getting long. Consider using context      │
│  pruning to reduce token usage without full summarization:      │
│                                                                  │
│  • /prune --keep-last 10    Keep only recent messages           │
│  • /prune --from-message ID Keep from a checkpoint forward      │
│  • /checkpoint "label"      Mark current point as checkpoint    │
│                                                                  │
│  This is faster than compaction and preserves more detail.      │
│                                                                  │
╰──────────────────────────────────────────────────────────────────╯
"""
        print(hint_message, file=sys.stderr)

        # Update state
        state["last_pruning_suggestion"] = compaction_count

    # Save updated state
    state["compaction_count"] = compaction_count
    save_state(session_id, state)

    # Allow compaction to proceed
    sys.exit(0)

if __name__ == "__main__":
    main()
