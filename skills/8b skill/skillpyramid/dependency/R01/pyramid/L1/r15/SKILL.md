---
name: dependency-r01-r15
description: |
  Ensure dictionary loading precedes mapping, with group expansion as a prerequisite
---

# Dependency-R01-R15: Dictionary & Group Expansion Preceding Mapping

## Purpose
Load the account dictionary before mapping, with group expansion (period, store, or account) as a required prerequisite to ensure source rows are available for mapping.

## When to Use
When mapping lines (`map_lines`) is required but source rows are missing, necessitating group expansion to expose necessary data structures.

## Inputs / Expected Context
- `available_outputs` must lack required expanded groups (`period_expanded`, `store_expanded`, or `account_expanded`).
- `starting_stock` includes `account_index` but not source rows.
- `load_dictionary` must succeed before `map_lines` is attempted.

## Workflow
1. [reuse skill: expand-group | when: expand group | provides: expand group]  
   Expand the required group (period, store, or account) using `expand_*` tools to expose source rows.  
2. **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary.  
3. **Map Lines**: Attempt `map_lines` to produce `mapped_rows` for aggregation.  
4. **Publish**: If mapping succeeds, publish the final output.

## Verification
Confirm `period_expanded`, `store_expanded`, or `account_expanded` appears in `available_outputs` before mapping. Validate `mapped_rows` is generated if no further processing is needed.

## Constraints / Guardrails
- **Single Group Expansion**: Only one group can be expanded per call. Multiple groups require sequential calls.  
- **Prerequisite Order**: `expand-group` must precede `load_dictionary` to ensure source rows are available.  
- **No Redundancy**: Reapplying `expand_*` on an already expanded group voids the candidate.  

## Output
`mapped_rows` for aggregation, contingent on successful group expansion and dictionary loading.
