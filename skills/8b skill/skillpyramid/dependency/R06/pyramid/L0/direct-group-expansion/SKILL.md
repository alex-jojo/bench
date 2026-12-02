---
name: direct-group-expansion
description: |
  Directly expand a single group (account, period, or store) to meet deliverables using the corresponding expansion tool.
---

### Direct Group Expansion

## Purpose
Expand a single group (account, period, or store) to generate the required expanded output without intermediate steps.

## When to Use
When the deliverable explicitly requires an expanded group output (e.g., `account_expanded`, `period_expanded`, `store_expanded`) and no derived outputs (e.g., `mapped_rows`, `store_totals`) are needed.

## Inputs / Expected Context
- A worksheet containing the base batch and required prerequisites (e.g., `base_worksheet`, `dictionary_attached` for account expansion).
- A specified group type (account, period, or store) to expand.

## Workflow
1. Apply the corresponding expansion tool (`expand_account`, `expand_period`, or `expand_store`) to the worksheet.
2. Verify the expanded group output (e.g., `account_expanded`) is available in `available_outputs`.
3. Publish the worksheet if the deliverable is satisfied by the expanded group alone.

## Verification
Confirm the expanded group output (e.g., `account_expanded`) is present in `available_outputs` and matches the required deliverable.

## Constraints / Guardrails
- **Single-use processing**: Applying the expansion tool again after the output is available voids the candidate.
- **Prerequisites**: Ensure the group is not already expanded; expansions are irreversible.
- **No intermediate steps**: This operation bypasses indexing, mapping, or aggregation unless explicitly required by the deliverable.

## Output
The expanded group output (e.g., `account_expanded`, `period_expanded`, `store_expanded`) directly satisfying the deliverable.
