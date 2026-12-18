---
name: expand-group
description: |
  Execute the atomic group expansion operation using the expand_* tool for a specific group type.
---

# Expand Group

## Purpose
Perform the atomic operation of expanding a specific group (store, period, or account) using the corresponding `expand_*` tool to produce the required expanded group output.

## When to Use
When the deliverable requires expanding a single group (store, period, or account) to produce the corresponding expanded group output.

## Inputs / Expected Context
The worksheet must contain the base supplier batch and any necessary prerequisites for the group expansion. The group must be the outermost remaining group.

## Workflow
1. [reuse skill: expand-group | when: group expansion needed | provides: group expansion via expand_* tool]
2. Apply the corresponding `expand_*` tool (e.g., `expand_store`, `expand_period`, or `expand_account`) based on the target group.
3. The tool produces the expanded group output (e.g., `store_expanded`, `period_expanded`, or `account_expanded`).

## Verification
Check that the expanded group output is available in `available_outputs` after applying the tool.

## Constraints / Guardrails
- The group must be the outermost remaining group.
- The corresponding `expand_*` tool must be used for the specific group.
- This operation is single-use and voids the candidate if reapplied.

## Output
The expanded group output (e.g., `store_expanded`, `period_expanded`, or `account_expanded`) as required by the deliverable.
