---
name: dependency-r08-r08
description: |
  Provisional Skill: Expand groups sequentially to unlock source_rows
---

### Provisional Skill:  
**Rule**: When the required output is `source_rows` and the starting_stock includes `account_index` and `dictionary_attached`, expand the period, account, and store groups in sequence using the `expand-group` skill before publishing. This sequence unlocks `source_rows` directly, bypassing the need for `map_lines` or `aggregate`.  

**Applicability**:  
- **Supported by Trajectory R08**: The steps `expand_period`, `expand_account`, and `expand_store` (steps 1–3) were performed in order, followed by `publish` (step 4). The terminal outcome confirmed success (`task_success`: true) with minimal calls (4).  
- **Observations**:  
  - After `expand_store` (step 3), `source_rows` appeared in `available_outputs`, indicating expansions unlock the required output.  
  - No need for `map_lines` or `aggregate` in this case, as `source_rows` was already present post-expansion.  

**Caveats**:  
- This rule applies to cases where `source_rows` is already available post-expansion. It does not generalize to scenarios requiring `map_lines` or `aggregate` (e.g., if `source_rows` is absent or needs transformation).  
- The order of expansions (`period → account → store`) is critical; deviations may void the candidate (as per tool constraints).  

## Purpose
Expand period, account, and store groups sequentially to unlock `source_rows` for publication.

## When to Use
- When the required output is `source_rows` and the worksheet lacks expanded group outputs.
- When `account_index` and `dictionary_attached` are present in `starting_stock`.

## Inputs / Expected Context
- `account_index` and `dictionary_attached` in `starting_stock`.
- The worksheet must not contain `period_expanded`, `account_expanded`, or `store_expanded` in `available_outputs`.
- The group order must be period → account → store to avoid voiding the candidate.

## Workflow
1. [reuse skill: expand-group | when: expand period | provides: period_expanded]
2. [reuse skill: expand-group | when: expand account | provides: account_expanded]
3. [reuse skill: expand-group | when: expand store | provides: store_expanded]
4. `publish` the worksheet once all expansions are complete.

## Verification
- Confirm `period_expanded`, `account_expanded`, and `store_expanded` appear in `available_outputs`.
- Ensure `source_rows` is present after expansions and before `publish`.

## Constraints / Guardrails
- **Order Requirement**: Expanding groups in a different order than period → account → store voids the candidate.
- **Prerequisite Check**: This skill assumes the expanded groups are missing from `available_outputs`. If present, this skill is unnecessary.
- **No Redundancy**: This skill only handles group expansion; it does not perform mapping or aggregation.

## Output
- `source_rows` available in `available_outputs` for publication.
