---
name: dependency-r09-r02
description: |
  Provisional Skill: Period Expansion for Target Output using shared group expansion
---

# Period Expansion

## Purpose
Expand the period group using the shared `expand-group` skill to produce the required `period_expanded` output.

## When to Use
When the deliverable requires `period_expanded` as the final output and the starting_stock includes the base worksheet and `account_index`. This skill assumes no additional grouping beyond period expansion.

## Inputs / Expected Context
The worksheet must contain the base supplier batch and `account_index`. The period group must be the outermost remaining group.

## Workflow
[reuse skill: expand-group | when: period expansion | provides: period_expanded]

## Verification
Check that `period_expanded` appears in `available_outputs` after applying the shared expansion operation.

## Constraints / Guardrails
- The period group must be the outermost remaining group.
- This operation is single-use and voids the candidate if reapplied.
- Intermediate expansions (e.g., `store_expanded`) are not required for achieving `period_expanded`.

## Output
The `period_expanded` output as required by the deliverable.
