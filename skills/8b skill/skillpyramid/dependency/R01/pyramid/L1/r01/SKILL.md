---
name: dependency-r01-r01
description: |
  Materialize Required Group via Expansion using expand-group
---

# Materialize Required Group via Expansion

## Purpose
Perform group expansion for period, store, or account using the `expand-group` skill to fulfill deliverable requirements.

## When to Use
When the deliverable requires exposing a grouped output (e.g., `period_expanded`, `store_expanded`, `account_expanded`) and the base worksheet lacks it.

## Inputs / Expected Context
- Group type: One of `period`, `store`, or `account` (determined by deliverable requirements)
- `available_outputs` must not include the target expanded group (e.g., `period_expanded`)

## Workflow
1. **Determine Group Type**: Identify the target group (period, store, or account) from the deliverable requirements.
2. [reuse skill: expand-group | when: group expansion needed | provides: expanded group output]
3. **Verify Availability**: Confirm the expanded group appears in `available_outputs` via `inspect` before proceeding.
4. **Publish**: If the deliverable requires only the expanded group, publish immediately after expansion.

## Verification
Check that the target expanded group (e.g., `period_expanded`) is present in `available_outputs` and matches the deliverable requirements.

## Constraints / Guardrails
- **Single Group Expansion**: Only one group can be expanded per call. Multiple groups require sequential calls.
- **Prerequisite Check**: Ensure the base worksheet contains required inputs (e.g., `base_worksheet`, `account_index`) before expansion.
- **No Redundancy**: Reapplying `expand-group` on an already expanded group voids the candidate.

## Output
The expanded group (e.g., `period_expanded`, `store_expanded`, `account_expanded`) as a standalone output.
