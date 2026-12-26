# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this sequence: index_accounts → load_dictionary → expand_account → expand_store → expand_period → map_lines → aggregate. Always verify account_index, period_expanded, and dictionary_attached before applying map_lines. Use `inspect` after key steps (e.g., after expanding account groups or loading dictionary) to confirm required outputs exist before publishing. Focus on required outputs first. Apply tools directly (e.g., load_dictionary → expand_account → map_lines) to produce needed results. Follow expansion sequence: store → period → account. Publish immediately when account_expanded is achieved. Avoid redundant expansions; inspect only at critical checkpoints (e.g., after dictionary loading or account expansion).


## Key Workflow Steps

1. Load dictionary first when dictionary_attached is required.
2. Expand account group before period or store groups unless explicitly needed.
3. Map lines after account expansion.
4. Publish immediately when deliverable criteria are met, not after processing.
5. Inspect only at critical checkpoints (e.g., after dictionary loading or account expansion).

- [processing-flow](references/processing-flow.md)

## File references/processing-flow.md

## Processing Flow Guidance

1. Always inspect available outputs before expanding any group.
2. Expand account and store groups first to establish context.
3. Check if period is exposed; if not, materialize the period key first.
4. Only expand period after confirming it is exposed.
5. Avoid publishing until all required outputs are explicitly achieved.

Use `inspect` to verify state at each step. Follow this sequence to avoid premature failures.

