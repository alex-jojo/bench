---
name: expand-group
description: |
  Expand a specific group (period, store, account) using the corresponding expand_* tool.
---

# Expand Group

## Purpose
Perform group expansion for period, store, or account using the appropriate `expand_*` tool.

## When to Use
When the deliverable requires exposing a grouped output (e.g., `period_expanded`, `store_expanded`, `account_expanded`) and the base worksheet lacks it.

## Inputs / Expected Context
- Group type: One of `period`, `store`, or `account`.
- `available_outputs` must not include the target expanded group (e.g., `period_expanded`).

## Workflow
1. **Determine Group Type**: Identify the target group (period, store, or account) from the deliverable requirements.
2. **Invoke Expand Tool**: Use the corresponding `expand_*` tool (e.g., `expand_period`, `expand_store`, `expand_account`) to generate the expanded group.
3. **Verify Availability**: Confirm the expanded group appears in `available_outputs` via `inspect` before proceeding.
4. **Publish**: If the deliverable requires only the expanded group, publish immediately after expansion.

## Verification
Check that the target expanded group (e.g., `period_expanded`) is present in `available_outputs` and matches the deliverable requirements.

## Constraints / Guardrails
- **Single Group Expansion**: Only one group can be expanded per call. Multiple groups require sequential calls.
- **Prerequisite Check**: Ensure the base worksheet contains required inputs (e.g., `base_worksheet`, `account_index`) before expansion.
- **No Redundancy**: Reapplying `expand_*` on an already expanded group voids the candidate.

## Output
The expanded group (e.g., `period_expanded`, `store_expanded`, `account_expanded`) as a standalone output.
