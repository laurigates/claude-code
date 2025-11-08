#!/bin/bash
# Session Start Hook for Context Pruning Plugin
# Informs Claude about available context management commands

cat <<'EOF'
{
  "additionalContext": "This session has the context-pruning plugin enabled. You have access to:\n- /prune: Lightweight context reduction without full summarization\n- /checkpoint: Mark important points in the conversation\n\nThese commands provide faster, more predictable context management compared to full compaction."
}
EOF
