---
name: dependency-r05-r12
description: |
  Ensure dictionary attachment is properly sequenced with group expansions to avoid irreversible failures in workflows requiring account dictionary linkage.
---

# Provisional Skill: Dictionary Attachment Dependency

## Purpose
Ensure dictionary attachment is properly sequenced with group expansions to avoid irreversible failures in workflows requiring account dictionary linkage.

## When to Use
When the `dictionary_attached` output is required as a prerequisite for mapping, indexing, or publication. This skill enforces proper sequencing with group expansions to prevent candidate voids.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `account_index` from starting_stock (if required by tool constraints)
- All exposed groups (`account_expanded`, `period_expanded`, `store_expanded`) must be available before dictionary attachment

## Workflow
[reuse skill: load-dictionary | when: dictionary_attached required | provides: account dictionary linkage]
1. Verify `dictionary_attached` is in `available_outputs` via `inspect`
2. Proceed to subsequent operations requiring dictionary linkage

## Verification
Confirm `dictionary_attached` appears in `available_outputs` after `load-dictionary` execution. Failure to produce this output voids the candidate.

## Constraints / Guardrails
- Single-use operation: Cannot be reapplied if already performed
- Mandatory prerequisite: Required before `map_lines`, `index_accounts`, or `publish` when dictionary linkage is needed
- Sequence dependency: Must occur after all group expansions (`expand_account`, `expand_period`, `expand_store`) to prevent candidate voids
- Tool-specific: Only produces `dictionary_attached`; no other outputs
