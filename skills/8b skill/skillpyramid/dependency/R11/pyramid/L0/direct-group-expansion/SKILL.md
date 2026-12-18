---
name: direct-group-expansion
description: |
  Expand a single group (account, store, or period) to produce the corresponding expanded output without additional processing steps.
---

# Direct Group Expansion

## Purpose
Expand a single group type (account, store, or period) to generate the required expanded output, enabling publication when the deliverable matches the expanded group.

## When to Use
When the target deliverable requires the direct expansion of a single group (account_expanded, store_expanded, or period_expanded) and no additional processing (e.g., mapping, aggregation) is needed.

## Inputs / Expected Context
- A worksheet containing the supplier's batch and available outputs.
- A deliverable requiring exactly one group expansion (account, store, or period) as the final output.
- No prerequisites like dictionary attachment or line mapping, unless explicitly required by the deliverable.

## Workflow
1. **Identify Target Group**: Determine which group type (account, store, or period) corresponds to the deliverable (e.g., `account_expanded` → `account`).
2. **Expand Group**: Apply the `expand_account`, `expand_store`, or `expand_period` tool directly to open the specified group.
3. **Verify Output**: Confirm the worksheet contains the expanded output (e.g., `account_expanded`, `store_expanded`, or `period_expanded`).
4. **Publish**: If the expanded output matches the deliverable, publish the worksheet to complete the task.

## Verification
- Check that the worksheet contains the expected expanded group output (e.g., `store_expanded` for a store deliverable).
- Ensure no intermediate steps (e.g., `map_lines`, `aggregate`) were performed, as they are unnecessary for direct expansion.

## Constraints / Guardrails
- **Applicable Only for Single Group Expansion**: This skill does not handle cases requiring multiple group expansions or downstream processing (e.g., aggregation).
- **No Dependency on Other Tools**: Assumes the deliverable does not require `load_dictionary`, `map_lines`, or `index_accounts` unless explicitly stated.
- **Group-Specific Behavior**: The workflow adapts to the group type but does not generalize beyond the three supported types.

## Output
The expanded group output (e.g., `account_expanded`, `store_expanded`, or `period_expanded`) directly satisfying the deliverable, ready for publication.
