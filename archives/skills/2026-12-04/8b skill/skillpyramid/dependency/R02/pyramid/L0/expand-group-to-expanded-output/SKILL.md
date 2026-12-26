---
name: expand-group-to-expanded-output
description: |
  Directly expand a single group (period, store, or account) to generate the corresponding expanded output and enable immediate publication.
---

# Expand Group to Expanded Output

## Purpose
Perform a direct expansion of a single group (period, store, or account) to produce the required expanded output (`period_expanded`, `store_expanded`, or `account_expanded`) and finalize the deliverable through publication.

## When to Use
- The deliverable explicitly requires one of the expanded outputs (`period_expanded`, `store_expanded`, or `account_expanded`).
- The worksheet already contains the base batch (`starting_stock`).
- No additional preprocessing (e.g., mapping, indexing) is required for the deliverable.

## Inputs / Expected Context
- A worksheet containing the supplier's base batch (`starting_stock`).
- A specified group type (period, store, or account) to expand.
- Sufficient work units to execute the `expand_*` tool and `publish`.

## Workflow
1. **Identify Group Type**: Determine which group (period, store, or account) needs expansion based on the deliverable.
2. **Execute Expansion**: Apply the corresponding `expand_*` tool (`expand_period`, `expand_store`, or `expand_account`) to generate the expanded output.
3. **Publish**: Immediately call `publish` to submit the worksheet as the deliverable, as no further processing is required.

## Verification
- Confirm the expanded output (`period_expanded`, `store_expanded`, or `account_expanded`) is present in the worksheet after the `expand_*` tool is applied.
- Ensure `publish` is called successfully without voiding the candidate.

## Constraints / Guardrails
- **Single Group Expansion**: Only one group may be expanded at a time. Expanding multiple groups is outside the scope of this skill.
- **No Preprocessing**: This skill assumes the base worksheet is preloaded and no additional steps (e.g., `load_dictionary`, `map_lines`) are required.
- **Irreversible Failure**: If the specified group is missing or the `expand_*` tool fails, the candidate is voided, and the task ends.

## Output
The worksheet containing the expanded output (`period_expanded`, `store_expanded`, or `account_expanded`) and the deliverable is published as-is.
