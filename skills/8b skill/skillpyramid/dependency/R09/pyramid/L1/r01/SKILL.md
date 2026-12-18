---
name: dependency-r09-r01
description: |
  Perform direct store expansion via shared expand-group operation for store_expanded output
---

# Direct Store Expansion for Required Output

## Purpose
Produce the `store_expanded` output by reusing the shared `expand-group` operation when the deliverable requires direct store expansion.

## When to Use
When the deliverable explicitly requires `store_expanded` and no other grouping or mapping operations are needed.

## Inputs / Expected Context
The worksheet must contain the base supplier batch and any necessary prerequisites for the group expansion. The store group must be the outermost remaining group.

## Workflow
1. [reuse skill: expand-group | when: expand store group | provides: store_expanded]
2. Verify `store_expanded` is available in `available_outputs` for publication.

## Verification
Check that the expanded group output is available in `available_outputs` after applying the tool.

## Constraints / Guardrails
- The store group must be the outermost remaining group.
- The `expand-group` skill must be used for store expansion.
- This operation is single-use and voids the candidate if reapplied.

## Output
The `store_expanded` output as required by the deliverable.
