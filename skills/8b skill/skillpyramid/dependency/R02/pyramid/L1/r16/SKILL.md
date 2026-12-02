---
name: dependency-r02-r16
description: |
  Provisional Skill: **Prerequisite Dependency for `map_lines` with Group Expansion**
---

# Provisional Skill: **Prerequisite Dependency for `map_lines` with Group Expansion**

## Purpose
Ensure the `account_index` is available for `map_lines` by leveraging group expansion to fulfill prerequisites and enable mapping.

## When to Use
- The deliverable requires `mapped_rows` via `map_lines`.
- The worksheet contains `starting_stock` and needs group expansion to meet prerequisites.
- `account_index` is missing but can be indirectly fulfilled via group expansion.

## Inputs / Expected Context
- A worksheet with `starting_stock` and unexpanded group data.
- Sufficient work units to execute `expand_account`, `index_accounts`, and `map_lines`.
- Optional: Explicit group type (e.g., `account`) if not inferred from context.

## Workflow
1. **[reuse skill: expand-group-to-expanded-output | when: group expansion needed | provides: expanded group output]**  
   Expand the `account` group using `expand_account` to generate `account_expanded`, ensuring the worksheet is primed for subsequent steps.  
2. **Execute Indexing**: Call `index_accounts` to create the `account_index` linking source accounts to supplier records.  
3. **Map Lines**: Proceed with `map_lines` to assign reporting lines to original postings, now supported by the available `account_index`.

## Verification
- Confirm `account_expanded` and `account_index` are present after expansion and indexing.  
- Validate `map_lines` executes without voiding the candidate, producing `mapped_rows`.

## Constraints / Guardrails
- **Group-Specific Expansion**: Only `account` groups are supported here; other groups require separate workflows.  
- **Order Sensitivity**: `expand_account` must precede `index_accounts` to avoid irreversible failures.  
- **Irreversible Failure**: Missing `account_index` or failed expansion voids the candidate, ending the task.

## Output
The worksheet with `account_expanded`, `account_index`, and `mapped_rows`, enabling downstream deliverables.
