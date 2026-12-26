---
name: dependency-r06-r03
description: |
  Expand store group directly using shared expansion capability
---

### Store Expansion for Target Output

## Purpose
Leverage the shared direct expansion capability to expand the store group when `store_expanded` is the sole deliverable.

## When to Use
When the work order requires only `store_expanded` and no additional grouping or derived outputs like `mapped_rows` or `store_totals`.

## Inputs / Expected Context
- Base worksheet with `base_worksheet` and required prerequisites (e.g., `dictionary_attached` for account-related expansions)
- Explicit requirement for `store_expanded` as the final deliverable

## Workflow
1. [reuse skill: direct-group-expansion | when: store expansion needed | provides: direct expansion of store group]
2. Verify `store_expanded` appears in `available_outputs`
3. Publish the worksheet if `store_expanded` satisfies the deliverable

## Verification
Confirm `store_expanded` is present in `available_outputs` and matches the required deliverable. Check that no intermediate steps (e.g., indexing, mapping) were executed.

## Constraints / Guardrails
- **Single-use processing**: Reapplying expansion voids the candidate
- **Prerequisites**: Ensure store group is not already expanded
- **No intermediate steps**: This workflow bypasses mapping/aggregation unless explicitly required

## Output
The `store_expanded` output directly satisfying the deliverable
